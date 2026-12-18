# Dockerfile review

- [ ] Base image pinned to a version (and a digest for anything shipped), not `latest`.
- [ ] Multi-stage: build tools are not in the final image.
- [ ] Runs as a non-root `USER`.
- [ ] No secrets in `ARG`, `ENV`, copied files or the image history.
- [ ] `.dockerignore` keeps `.git`, env files and build output out of the context.
- [ ] Dependency install happens before copying the source, so it caches.
- [ ] `CMD`/`ENTRYPOINT` in exec form.
- [ ] Healthcheck for long-running services.
- [ ] Built and run once locally; image size checked.
