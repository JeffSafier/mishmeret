"""The built hook under Claude Code (notes/PLAN-BRIEF-HOOK.md, "THE CLAUDE CODE CHECK"; mishmeret-verifier's #1076
HIGH 1): a scratch project with Mishmeret's config and two placeholder briefs - one under the cap, one over it (no
mark) - and for each, a `claude -p` session (haiku) whose SessionStart hook runs this tree's board_hook.py as that
role, then a real `/compact` (`--resume ... "/compact"`). The transcript's hook_additional_context for the compaction
is read, never the model's answer: the whole brief, or its first part and the heading's lines, and no "Output too
large". The scratch project's own Board folder: nothing reaches the live Board. Each run is two short model calls.

    python3 notes/brief-hook/check_hook.py SCRATCH
"""
import glob
import json
import os
import shutil
import subprocess
import sys
import uuid

TREE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WRAP = r'''import json, os, subprocess, sys
data = json.load(sys.stdin)
data["agent_type"] = sys.argv[1]            # the session runs as this role, as `claude --agent ROLE` would
env = dict(os.environ, MISHMERET_CONFIG=sys.argv[2], MISHMERET_BOARD_DIR=sys.argv[3])
out = subprocess.run([sys.executable, sys.argv[4]], input=json.dumps(data), capture_output=True, text=True, env=env)
sys.stdout.write(out.stdout)
'''
BRIEFS = {"mishmeret-builder": 60, "mishmeret-operator": 460}     # lines of 66 characters: 3,960 and 30,360


def line(i):
    return f"{f'Line {i:05d}: a placeholder rule of the brief, kept short and plain':<63}\n"


def recorded(sid):
    """The compaction's hook_additional_context as Claude Code recorded it for the model, or None."""
    paths = glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}.jsonl"))
    found = None
    for text in open(paths[0], encoding="utf-8") if paths else ():
        rec = json.loads(text)
        att = rec.get("attachment") or {}
        if att.get("type") == "hook_additional_context" and "Your brief" in json.dumps(att):
            found = att        # the last one: the compaction's (a start hands nothing back)
    return found


def main(scratch):
    proj = os.path.join(scratch, "proj")
    shutil.rmtree(proj, ignore_errors=True)
    os.makedirs(os.path.join(proj, ".claude"))
    os.makedirs(os.path.join(proj, "notes"))
    config = os.path.join(proj, ".claude", "mishmeret.json")
    shutil.copy(os.path.join(TREE, ".claude", "mishmeret.json"), config)
    for role, n in BRIEFS.items():
        with open(os.path.join(proj, "notes", f"BRIEF-{role}.md"), "w", encoding="utf-8") as fh:
            fh.write("".join(line(i) for i in range(1, n + 1)))
    wrap = os.path.join(scratch, "wrap.py")
    with open(wrap, "w", encoding="utf-8") as fh:
        fh.write(WRAP)
    for role, n in BRIEFS.items():
        work = os.path.join(scratch, f"w-{role}")
        os.makedirs(work, exist_ok=True)
        settings = os.path.join(scratch, f"settings-{role}.json")
        command = " ".join(map(str, (sys.executable, wrap, role, config, os.path.join(scratch, "board"),
                                     os.path.join(TREE, "mishmeret", "board_hook.py"))))
        with open(settings, "w", encoding="utf-8") as fh:
            json.dump({"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": command}]}]}}, fh)
        sid = str(uuid.uuid4())
        for args in (["--session-id", sid, "Reply with the single word: ready"], ["--resume", sid, "/compact"]):
            subprocess.run(["claude", "-p", "--model", "haiku", "--settings", settings, *args], cwd=work,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
        att = recorded(sid)
        if att is None:
            print(f"{role} ({n * 66:,} characters): no brief recorded")
            continue
        text = json.dumps(att)
        content = att.get("content")       # each SessionStart hook's text: a plugin's own may stand beside ours
        content = next(c for c in ([content] if isinstance(content, str) else content) if "Your brief" in c)
        heading = content.split("\n")[0]
        kept = sum(f"Line {i:05d}:" in content for i in range(1, n + 1))
        print(f"{role} ({n * 66:,} characters): {len(content):,} recorded, 'Output too large' "
              f"{'IN' if 'Output too large' in text else 'not in'} it, lines 1-{kept} of {n} in it; "
              f"heading: {heading}")


if __name__ == "__main__":
    main(sys.argv[1])
