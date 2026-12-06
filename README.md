# Deja Vu Music Cydia Repository

Deja Vu Music packages from **Dev-in-the-BM**.

**Cydia source: https://dev-in-the-bm.github.io/Cydia/**

Add that address in **Cydia → Sources → Edit → Add**, then refresh Sources. Cydia offers an update when a newer Debian version is published under the same package ID. Updates are not installed automatically.

## Deja Vu Music

Deja Vu Music is a music player for jailbroken iPhone and iPod touch running iOS 5.1 or later. It is a fork of [Groovelet](https://github.com/Stiven-Gjekaj/Groovelet) by [Stiven Gjekaj](https://ko-fi.com/stivengjekaj). The app retains the original author credit in its package metadata and About screen.

The package ID is `quest.devinthebm.dejavu.music`. Keep that ID for updates and increase the Debian version each time. The package targets the legacy `iphoneos-arm` architecture and depends on firmware 5.1 or later and `ldid`.

### Older Cydia versions

Stock Cydia on older iOS versions may not connect to GitHub Pages because its TLS support is older than the HTTPS settings GitHub requires. If the source does not refresh, use a newer APT client such as Zebra or install a compatible TLS fix first. This affects the connection to the source, not the package format.

## Publish an update

1. Build and test the `.deb` in the [app source repository](https://github.com/Dev-in-the-BM/Groovelet-iOs-5).
2. Add a new versioned installer to `packages/`, for example `quest.devinthebm.dejavu.music_1.0.6_iphoneos-arm.deb`. Keep prior versions and never replace bytes under a version already published.
3. Push to `main`. The **Publish Cydia repository** Action validates the catalog, regenerates the website and compressed APT indexes, then deploys them to GitHub Pages.
4. Wait for the Action to finish, then refresh Sources in Cydia or Zebra.

Do not edit generated `Packages` files or create a new source URL for an update. Package compatibility and dependencies remain in effect for every release.

## Repository files

- `repository.json` sets the public repository name and source URL.
- `packages/*.deb` contains published installers.
- `assets/CydiaIcon.png` is the 64×64 Deja Vu Music icon shown by Cydia.
- `tools/build.py` creates root-level flat indexes and standard `dists/stable/main/binary-<architecture>/` indexes, plus checksums.
- `.github/workflows/publish.yml` validates pull requests and deploys pushes to `main`.

The repository is hosted over HTTPS and is not GPG-signed. Repository tooling and website are MIT-licensed; Deja Vu Music retains the license stated in its app source repository.
