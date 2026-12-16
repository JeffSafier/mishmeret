"""Where Claude Code cuts a SessionStart hook's additionalContext (notes/PLAN-BRIEF-HOOK.md; mishmeret-verifier's
#1076 HIGH 1): for each size, a `claude -p` run at startup in a scratch folder of its own, one hook whose context is
exactly that many characters, a marker on its last line; then the session's transcript is read for what Claude Code
recorded as the model's - its hook_additional_context attachment, the whole context (the end marker in it) or its
"Output too large" preview. Not read: the hook_success record (the hook's raw stdout, always whole), and the model's
answer (it may open the saved file itself). A SIZE ending in `h` fills with a two-byte letter: characters or bytes.
Each run is one short model call (haiku).

    python3 measure_cut.py SCRATCH SIZE...      # e.g. 9990 10000 10001 9000h
"""
import glob
import json
import os
import subprocess
import sys
import uuid

HOOK = r'''import json, sys
n = int(sys.argv[1])
end = "CUT-END-MARK\n"
head = "CUT-START-MARK\n"
body = (sys.argv[2] * 63 + "\n") * n          # a fill of two-byte letters tells characters from bytes
text = (head + body)[: n - len(end)] + end
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))
'''


def recorded(sid):
    """The hook context Claude Code recorded in the session's transcript: 'whole', 'cut', or 'absent'."""
    paths = glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}.jsonl"))
    if not paths:
        return "absent"
    for line in open(paths[0], encoding="utf-8"):
        rec = json.loads(line)
        # what the model reads: the hook_additional_context attachment - not hook_success, the hook's raw stdout
        if (rec.get("attachment") or {}).get("type") != "hook_additional_context" or "CUT-START-MARK" not in line:
            continue
        if "Output too large" in line:
            return "cut"
        return "whole" if "CUT-END-MARK" in line else "cut"
    return "absent"


def main(scratch, sizes):
    hook = os.path.join(scratch, "hook.py")
    with open(hook, "w") as fh:
        fh.write(HOOK)
    for size in sizes:
        n, fill = (int(size[:-1]), "א") if size.endswith("h") else (int(size), "x")    # 9000h: Hebrew alef
        work = os.path.join(scratch, f"w{size}")
        os.makedirs(work, exist_ok=True)
        settings = os.path.join(scratch, f"settings-{size}.json")
        with open(settings, "w") as fh:
            json.dump({"hooks": {"SessionStart": [{"hooks": [{"type": "command",
                                                              "command": f"python3 {hook} {n} {fill}"}]}]}}, fh)
        sid = str(uuid.uuid4())
        run = subprocess.run(["claude", "-p", "--model", "haiku", "--settings", settings, "--session-id", sid,
                              "Reply with the single word: ready"], cwd=work, stdin=subprocess.DEVNULL,
                             capture_output=True, text=True, timeout=300)
        print(f"{size} characters: {recorded(sid)} (rc {run.returncode})", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
