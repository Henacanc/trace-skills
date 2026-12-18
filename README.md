# Trace skills

Instructions for coding agents, installed per project with
[Trace](https://usetrace.dev):

```
trace skill list
trace skill info postgres      # read exactly what it tells your agents
trace skill install postgres   # Pro
trace skill remove postgres
```

Installing writes `.trace/skills/<name>/` and adds `@.trace/skills/<name>/CLAUDE.md` to
the project's CLAUDE.md, so new Claude Code sessions there follow it. Agents using the
Trace MCP server can install one with the `trace_skill_install` tool, after asking you.

| Skill | What it covers |
|---|---|
| `postgres` | Safe migrations, parameterized queries, constraints, row-level security |
| `docker` | Pinned multi-stage images, non-root, no secrets in images, careful cleanup |
| `git-workflow` | Small reviewed commits, no force-push to shared branches, secret checks |

## How a skill is made

```
skills/<name>/
  meta.json   {"version": "1.0.0", "description": "..."}
  CLAUDE.md   the instructions (required)
  *.md, *.txt up to 15 more files, at most 3 folders deep
```

Then run `python3 tools/build_index.py` and commit `index.json` with the skill. CI runs
`python3 tools/build_index.py --check` and fails if the index is out of date.

`index.json` pins every file by sha256 and size. The `trace` CLI refuses a file that
doesn't match, a name that isn't lowercase letters, digits and dashes, any file that isn't
`.md` or `.txt`, hidden names, `..` and links. Limits: 16 files, 128 KiB each, 512 KiB per
skill. Nothing in a skill is ever run; it is text your agents read.

## Writing a good skill

- Rules an agent can follow and check, not essays. Say what to do, and why when it
  isn't obvious.
- Name what needs the user's yes (deleting data, pushing, force-pushing) and say to ask.
- Defer to the project: start with "unless the project's own CLAUDE.md says otherwise".
- End with which Trace nodes to push, so the work is in the graph.
