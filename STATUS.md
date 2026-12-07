# Current status

Updated 2026-12-06.

## Published repository

The Deja Vu Music Cydia source is live at `https://dev-in-the-bm.github.io/Cydia/`. GitHub Pages deploys the generated `site/` from this repository. The current package is `quest.devinthebm.dejavu.music` version 1.0.5 (`iphoneos-arm`).

The first Cydia listing was empty because `Release` advertised `Suite: stable` and `Components: main`, while the generator only created root-level package indexes. The generator now publishes the standard paths under `dists/stable/main/binary-iphoneos-arm/` as well as flat root indexes. Unit tests, repository verification, and the GitHub Actions build/deploy passed. The user refreshed Cydia and confirmed that Deja Vu Music appeared.

The app README points to the Pages source URL. App source and future package metadata point to `https://github.com/Dev-in-the-BM/Deja-Vu-Music`. The already-published 1.0.5 `.deb` retains its previous `Homepage` field; do not replace the published file under the same version. Include the corrected metadata in a future package version. Older stock Cydia may need a TLS fix to connect to GitHub Pages.

## Follow-up

Pushes to `main` did not launch the Actions workflow during setup. A manual workflow dispatch deployed the index-layout fix successfully. Investigate this before relying on automatic deployments for the next package update.
