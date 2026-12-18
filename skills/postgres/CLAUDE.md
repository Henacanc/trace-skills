# Skill: Postgres

How to work on a PostgreSQL database in this project. Follow these rules unless the
project's own CLAUDE.md says otherwise; the project wins.

## Ask before you touch data

- Never run `DROP`, `TRUNCATE`, `DELETE` or `UPDATE` without a `WHERE` against anything
  but a local or test database without the user saying yes in this session.
- Before any command, know which database you are connected to. Print the connection
  target (host and database name, never the password) and check it is the one you mean.
- Production credentials are not yours to use. If you only have production access, stop
  and ask.

## Schema changes go through migrations

- Every schema change is a new migration file in the project's migrations folder, using
  the tool the project already uses. Do not change the schema by hand.
- Never edit a migration that has run anywhere but your machine. Write a new one.
- Each migration does one thing and can be read in a minute. Say in a comment why, not
  what.
- If the tool supports down migrations, write one and run up, down, up locally.

## Migrations that don't lock the table

On a table with real traffic, assume every lock is felt by users.

- Set `lock_timeout` (a few seconds) at the top of a migration so it fails instead of
  queueing behind a long transaction and blocking everything after it.
- Add columns as nullable or with a constant default. Backfill in batches in a separate
  step, then add `NOT NULL` (via a `CHECK ... NOT VALID` constraint, then `VALIDATE`).
- Create indexes with `CREATE INDEX CONCURRENTLY` (outside a transaction block). Drop
  them with `DROP INDEX CONCURRENTLY`.
- Add foreign keys and checks as `NOT VALID`, then `VALIDATE CONSTRAINT` separately.
- Renaming or dropping a column the running code still reads breaks the deploy. Ship it
  in steps: stop reading, deploy, then drop.

## Queries

- Always use parameters (`$1`, `?`, or the driver's placeholders). Never build SQL by
  joining strings with values from users, files or the network.
- Select the columns you need, not `*`, in application code.
- A query that runs per row of another query is an N+1: fetch in one query or batch.
- Put writes that must succeed together in one transaction. Keep transactions short; no
  network calls inside them.
- Use `EXPLAIN` to check a slow query's plan. `EXPLAIN ANALYZE` runs the query, so only
  use it on writes inside a transaction you roll back, and never on production.

## Types and constraints

- Time is `timestamptz`, stored in UTC. Money is `numeric` or integer cents, never `float`.
- Primary keys are `bigint` identity or `uuid`, whichever the project already uses.
- Put rules in the database when they must always hold: `NOT NULL`, `UNIQUE`, `CHECK`,
  foreign keys. Application checks are for friendly messages, not for integrity.
- Index the columns you filter and join on, including every foreign key.

## Row-level security

- Treat `CREATE POLICY`, `ALTER POLICY` and `ENABLE ROW LEVEL SECURITY` as security
  changes: explain to the user who can now read or write what, and add a test that a
  user who should be refused is refused.
- Remember the table owner and superusers bypass RLS unless `FORCE ROW LEVEL SECURITY`.

## Tests

- Tests run against a real Postgres (a container or a test database), not a mock, and
  each test starts from a known state.
- When you fix a query bug, add a test with the data that broke it.

## Record it in Trace

- Push a `decision` node for schema choices (a new table, a key type, a denormalization)
  with the reason, and connect it to the migration's `code` node.
- Push an `error` node when a migration fails or a query is slow, with the plan or the
  error text in the detail.

See `migration-checklist.md` in this folder before you open a pull request with a
migration.
