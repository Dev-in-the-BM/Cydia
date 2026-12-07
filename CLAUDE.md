# Project notes

This repository publishes Deja Vu Music as an APT/Cydia source. It is separate from the app source repository, `Dev-in-the-BM/Deja-Vu-Music`.

## Repository identity and release format

- Public source URL: `https://dev-in-the-bm.github.io/Cydia/`.
- `repository.json` controls the repository name, label, description, Pages URL, and GitHub project link.
- `packages/*.deb` contains versioned installer files. Keep the same Debian package ID for updates, increase the package version, retain previous files, and never replace an existing version with different bytes.
- The current package is `quest.devinthebm.dejavu.music` version 1.0.5, architecture `iphoneos-arm`.
- `assets/CydiaIcon.png` is the repository icon.

## Index generation and publishing

- `tools/build.py` scans the real `.deb` files and builds the HTML listing, checksums, and compressed APT indexes in the ignored `site/` directory.
- Publish both flat index files at the source root and standard distribution indexes at `dists/stable/main/binary-<architecture>/`. The `Release` metadata advertises `stable/main`; some clients request the distribution paths directly.
- `tools/verify.py` checks package payload hashes, compressed indexes, Release checksums, package links, and the standard distribution indexes.
- `.github/workflows/publish.yml` validates and deploys `site/` to GitHub Pages using Actions. During initial setup, pushes did not start runs; a manual `workflow_dispatch` published the source. Check and repair push-trigger behavior before relying on it for future updates.
- GitHub Pages is HTTPS-only. Older stock Cydia clients may require a TLS fix or a newer APT client.

The repository tooling and website use the included MIT license. Each package retains its own license and attribution.
