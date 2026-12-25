# pubtools

These are Sustenaut's own builds of third-party command-line tools that publish no binary
of their own, built once for the whole fleet. CI then downloads a tool at a pinned sha256
instead of running `cargo install` on every cache miss
(operating-plane/label-release/prebuilt-tools.md).

Only tools with no upstream binary are built here. Today that is cargo-vet: its GitHub
releases carry none (checked 2026-12-24). Tools that ship binaries, such as `pub` from
publet, cargo-deny and pubrel, are downloaded from their own releases.

## How a build happens

1. Add the crate to `tools.json` in a reviewed pull request.
2. Publish a release tagged `CRATE-VERSION`, for example `cargo-vet-0.10.5`.
3. `.github/workflows/build.yml` then does the rest, on a GitHub-hosted runner:
   - runs `cargo install --locked CRATE --version =VERSION` from crates.io for each
     target in `tools.json`;
   - packs `BIN-VERSION-TARGET.tar.gz` with its `.sha256`;
   - attests the archives' build provenance;
   - attaches whatever the release lacks.
   To build a release again, run the workflow by hand with its tag.

Nothing downloads trusting this repository alone. pubrules pins each archive's sha256 in
its own `tools.json`, in a reviewed pull request. Its installer (`pubrules tools install`):
- checks that pin, not the `.sha256` file beside the archive;
- checks the provenance with `gh attestation verify --repo Sustenaut/pubtools`.

## Tests

```sh
python3 -m pytest tests
```
