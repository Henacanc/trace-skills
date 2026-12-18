# Skill: Docker

How to write and run containers in this project. Follow these rules unless the project's
own CLAUDE.md says otherwise; the project wins.

## Ask before you delete

- `docker system prune`, `docker volume rm`, `docker compose down -v` and removing
  images or containers you didn't create in this session delete the user's data or
  cache. Ask first, and say what will be lost.
- Don't stop or restart containers you didn't start unless the user asks.

## Dockerfiles

- Pin the base image to a version tag, and to a digest (`image:tag@sha256:...`) for
  anything that ships. Never build on `latest`.
- Use a multi-stage build: compile in a builder stage, copy only the result into a small
  runtime image (distroless, `-slim` or alpine, whichever the project uses).
- Run as a non-root user: create one and add `USER` before `CMD`.
- Order layers from least to most often changed: system packages, then dependency
  manifests and install, then source. This keeps rebuilds fast.
- Combine `apt-get update` and `apt-get install` in one `RUN`, use
  `--no-install-recommends`, and remove the package lists in the same layer.
- Keep a `.dockerignore` that leaves out `.git`, build output, local env files and
  `node_modules`/`target` style folders.
- Use `COPY`, not `ADD`, unless you need `ADD`'s archive extraction.
- Use the exec form for `CMD` and `ENTRYPOINT` (`["app", "--flag"]`) so signals reach
  the process and it can shut down cleanly.
- Add a `HEALTHCHECK` (or the orchestrator's equivalent) for long-running services.

## Secrets

- Never put secrets in a Dockerfile, an `ARG`, an `ENV`, or a file that gets copied into
  the image. They stay in the image history for anyone who can pull it.
- Pass build-time secrets with BuildKit (`RUN --mount=type=secret,...`) and run-time
  secrets through the environment or the orchestrator's secret store.
- Check `docker history` or the image filesystem if you suspect a secret got in, and
  tell the user: rotating it is the fix, rebuilding is not enough.

## Running

- One main process per container. Log to stdout and stderr; don't write log files inside
  the container.
- Keep state in named volumes or outside services, so containers can be replaced.
- Publish ports to `127.0.0.1` in local compose files unless the user wants them reachable
  from the network.
- Set memory and CPU limits for anything that runs next to other services.

## Compose for local development

- `compose.yaml` describes the local stack. Use healthchecks with
  `depends_on: condition: service_healthy` instead of sleeps.
- Put local-only settings in `compose.override.yaml` or an env file that is git-ignored.

## Checking your work

- Build the image and run it once before saying a Dockerfile change works.
- Check the final image size, and that `whoami` in the container is not root.
- If the project has an image scanner (Trivy, Grype, Docker Scout), run it on images
  you changed.

## Record it in Trace

- Push a `decision` node when you choose a base image or change how the service runs,
  with the reason.
- Push a `discovery` node for anything surprising about the build (a cache that never
  hits, a 2 GB layer) so the next session doesn't rediscover it.

See `dockerfile-review.md` in this folder for a quick review list.
