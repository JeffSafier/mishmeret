# A project set up by setup_project.py runs agents.sh, and its agent files link the skills (#580, #510)

The reviewer's Board #77 A (2026-12-15 15:13): the Norm fix, with the link step (#510) in the same piece, right after
the wrapper hole's build goes to the verifier. Branch `builder-norm-fix`, from main 8370090.

## The case

- #580 (norm-operator's, relayed by the reviewer, checked by mishmeret-operator on main): a project set up by
  setup_project.py cannot run agents.sh or the watch. mishmeret/project_shim.py, the shim's helper it writes, has
  no `--sh` mode; Mishmeret's own .claude/mishmeret_shim.py has it (main(), line 225), and so does the first
  project's hand-made shim. setup_project.py writes no root agents.sh or agents-morning.sh: it names agents.sh only
  in two comments, on pi_start's line (lines 28, 237). So Norm, at b330abc, has no agents.sh.
- #510 (norm-operator's, through the reviewer, checked by mishmeret-operator): setup_project.py writes each Claude
  Code role's agent file with a start line that lacks the shipped skills' link step. Lines 122-124 write `cd <tree>
  && claude --agent <role> --name <role>`, while the printed start step (lines 232-236) is `cd <tree> && { python3
  .claude/link_skills.py; claude --agent <role> --name <role>; }`. A role started from its agent file's line
  does not relink `.claude/skills/`, so after a pin move its skills point to the old pin. Norm's operator was
  started that way on 2026-12-14; no harm yet.

## The build

1. project_shim.py takes the `--sh` mode: `main(argv)` = `--sh NAME OLD ARGS...`, run by `/bin/bash` from the
   pin's `mishmeret/NAME` with ARGS after the same checks (the pin's tree, this project's config set, MISHMERET_AS),
   and `if __name__ == "__main__": sys.exit(main(sys.argv[1:]))`. It is .claude/mishmeret_shim.py's main() less
   its visitor hint (project_shim.py has no visitor mode). Without `--sh`, its usage and exit 2. A missing pin
   gives its sentence and exit 1, as a command's.
2. setup_project.py writes the root `agents.sh` and `agents-morning.sh`, each `exec python3 "<root>/.claude/
   mishmeret_shim.py" --sh NAME NAME "$@"` with the root found from the script's own folder (as Mishmeret's own
   root scripts), mode 0755. They are written only where the pin has `mishmeret/<NAME>` (as check.py's shim is
   only where the pin has check.py). A project's own file of that name is never replaced: it is KEPT and said.
3. #510: each Claude Code role's agent file names the start line the printed step gives, `cd <tree> && {
   python3 .claude/link_skills.py; claude --agent <role> --name <role>; }`, where the pin has the linker; without
   it, the line as now. The linker is decided before the files are made, from the pin the project keeps (its
   config's, else this run's). A pi role's line is unchanged: it passes its skills by path.
4. The docs: docs/REFERENCE.md's "The guard alone" lists the two scripts, and that the agent file's line links the
   skills; the docstring of setup_project.py says the same.

## The tests (tests/test_setup_project.py)

- The written project's agents.sh, run by bash, runs a placeholder tree's `mishmeret/agents.sh` (MISHMERET_TREE)
  with its arguments, the project's `.mishmeret/config.json` as MISHMERET_CONFIG and `agents.sh` as MISHMERET_AS -
  through the written project_shim.py. The same for agents-morning.sh. The written shim without `--sh`: usage, 2.
- The two scripts are written executable; a project's own agents.sh is KEPT; a pin without the script writes none.
- Each Claude Code role's agent file holds the printed step's start line, link step included; with a pin that has
  no linker, neither has it; a pi role's file is as now.
- Each new test is shown red with its rule taken out (mutation rows, notes/test-audit/).

## Left, said

- A project set up before this keeps its shim, its agent files and any root scripts of its own: setup_project.py
  never replaces a project's file. Its rerun says KEPT for the shim ("it differs from mishmeret/project_shim.py")
  and the agent files. Norm's operator copies the new project_shim.py over `.claude/mishmeret_shim.py` and reruns
  setup with `--write` for the two scripts, then fixes the agent files' start lines by hand (or removes them and
  reruns). This is said in the notice to the operator, not automated.
- The watch's install (`agents-morning.sh --install-watch`) is the operator's step, in the mishmeret-sessions
  skill; setup does not print it.
