# Migration checklist

Go through this before asking for review of a pull request with a migration.

- [ ] The migration is a new file; no applied migration was edited.
- [ ] It ran up, down and up again on a local database.
- [ ] `lock_timeout` is set, so it fails fast instead of blocking the table.
- [ ] New indexes use `CONCURRENTLY`.
- [ ] New `NOT NULL`, foreign keys and checks on big tables are added `NOT VALID`, then
      validated in a separate step.
- [ ] Backfills run in batches, outside the schema migration.
- [ ] The code deployed before this migration still works after it (and the reverse,
      if the deploy can roll back).
- [ ] Every new foreign key column has an index.
- [ ] Policies or grants that changed are explained in the pull request, with a test.
- [ ] A `decision` or `code` node in Trace says why the schema changed.
