# Skill: Git workflow

How to use git in this project. Follow these rules unless the project's own CLAUDE.md
says otherwise; the project wins.

## Ask before anything others can see or you can't undo

- Ask before `git push`, before opening or merging a pull request, and before creating
  tags or releases.
- Never force-push a branch someone else may have pulled (`main`, `master`, release
  branches, any branch with an open pull request) unless the user asks for exactly that.
  When you must, use `--force-with-lease`, never plain `--force`.
- Never run `git reset --hard`, `git clean -fd`, `git checkout -- .` or `git stash drop`
  on work you didn't make in this session without asking. They delete uncommitted work.
- Don't rewrite history that has been pushed.
- Don't skip hooks (`--no-verify`) or signing. If a hook fails, fix the cause or ask.

## Before every commit

- Run `git status` and read it. Stage files by name; don't `git add -A` or `git add .`
  without checking what that includes.
- Read `git diff --staged` before committing. Look for secrets (keys, tokens, `.env`
  files, credentials in config), debug prints, and files that don't belong.
- If a secret was committed, don't just delete it in a new commit: tell the user, because
  the key has to be rotated.
- Run the project's tests and linters for what you changed.

## Commits

- One logical change per commit. A refactor and a behaviour change are two commits.
- Commit messages: a short summary line (around 50 characters, imperative: "fix",
  "add"), a blank line, then why the change was needed. Follow the project's convention
  if it has one (Conventional Commits, a ticket prefix).
- Commit only when the user asked for a commit, or the project says to commit as you go.

## Branches

- Work on a branch, not on `main`/`master`, unless the user says otherwise. Name it after
  the change: `fix/login-timeout`, `feat/export-png`.
- Before starting, make sure the branch is up to date with the base branch.
- Prefer rebasing your own unpushed commits onto the base branch to keep history linear;
  merge when the branch is shared. Follow the project's choice if it has one.

## Conflicts

- Read both sides before resolving. Keep both changes when both are needed; never
  resolve a conflict by taking one side wholesale without understanding the other.
- After resolving, build and run the tests before continuing the rebase or merge.
- If a rebase gets confusing, `git rebase --abort` returns you to where you started.

## Pull requests

- The description says what changed, why, and how it was tested. Link the issue.
- Keep pull requests small enough to review in one sitting. Split them if not.
- Respond to review comments in code or in a reply; don't resolve threads silently.

## Record it in Trace

- After a commit, push a `code` node with the commit hash and summary in the detail, and
  connect it to the plan or decision it implements.
- Push a `decision` node when you choose how to split work into branches or pull
  requests, and a `handoff` node with the branch name when you stop mid-way.
