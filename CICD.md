# CI/CD

Three GitHub Actions workflows. The macOS ones run on `macos-15` with Xcode pinned to
**16.2**; Swift packages (`swift-sodium`, `BigInt`, `Keycap`, `Updraft`) are
resolved by `xcodebuild` on the runner (which has network access); nothing is
vendored. The Linux one runs on `ubuntu-latest`.

**Mac jobs.** GitHub has few Mac machines, so the Mac jobs run only for releases and
when started by hand (`gh workflow run ci.yml --ref <branch>`). On pull requests and
pushes to `main` they are skipped.

## CI — `.github/workflows/ci.yml`

Runs when started by hand. On pull requests and pushes to `main` its job is skipped.

1. Checkout, check that `NSHumanReadableCopyright` states the Unlicense, select Xcode
   16.2, install `xcbeautify`.
2. `xcodebuild -resolvePackageDependencies` (explicit, so resolution failures are obvious).
3. `xcodebuild clean test` with `CODE_SIGNING_ALLOWED=NO`.
4. Check that `Third-Party-Notices.txt` is in the built `Gans.app`.
5. On failure, upload `TestResults.xcresult`.

Local equivalent:

```bash
set -o pipefail
xcodebuild -project Gans.xcodeproj -scheme Gans \
  -destination 'platform=macOS' CODE_SIGNING_ALLOWED=NO clean test | xcbeautify
```

## Linux — `.github/workflows/linux.yml`

Runs on pull requests and pushes to `main` / `claude/**`, on `ubuntu-latest` (24.04):

1. Install the runtime dependencies from `linux/packaging/debian/control.in` plus the
   headless test rig (Xvfb, xdotool, a private session bus, GNOME's media-keys schema,
   libsodium-dev) and the package validators.
2. `python3 -m unittest discover -s tests -t . -v` in `linux/` (unit, Xvfb GUI, packaging
   and end-to-end tests).
3. `packaging/build-deb.sh`, `lintian --fail-on error`, then `apt install ./gans_*.deb`
   and a smoke run of the installed `gans --version`.
4. Upload the `.deb` as the `gans-deb` artifact, repack it as a Flatpak bundle, and
   start that on a virtual screen (`scripts/test-flatpak.sh`).
5. Job `rpm`: repack the same `.deb` with `scripts/build-rpm.sh` and `rpm/gans.spec`, then
   install the `.rpm` in clean Fedora and openSUSE Tumbleweed containers
   (`scripts/test-rpm.sh`) and load the modules the app imports.

Local equivalent: `cd linux && python3 -m unittest discover -s tests -t . && packaging/build-deb.sh`.

## Release — `.github/workflows/release.yml`

Triggered by pushing a `v*` tag (the tag is the source of truth for the version).

0. Job `linux-deb` (`ubuntu-latest`): build `gans_<version>_all.deb` with `VERSION` from
   the tag, run lintian, upload it as an artifact, and repack it as a Flatpak bundle.
   Job `linux-rpm` repacks and checks the `.rpm` as above. The macOS job below `needs` both.
1. Check that `NSHumanReadableCopyright` states the Unlicense, and derive `VERSION` from
   the tag (`v1.2.0` → `1.2.0`).
2. Resolve packages, then build Release unsigned with the version baked in.
3. Check `Third-Party-Notices.txt` in the app, then **ad-hoc sign** (`codesign --force
   --deep --sign -`) — required to launch on Apple Silicon, but **not** a Developer ID
   signature and **not** notarized.
4. Package a `.zip` (`ditto`) and a `.dmg` (`create-dmg`), and check the notices in both.
5. Download the Linux artifacts and publish a GitHub Release with all five assets (`.dmg`,
   `.zip`, `.deb`, `.rpm`, `.flatpak`), Gatekeeper-bypass notes, and Linux install notes.

No secrets, certificates, or notarization credentials are used — distribution is
intentionally unsigned (same model as the sibling apps).

## Cutting a release

```bash
scripts/release.sh 1.2.0 --push
```

This bumps `MARKETING_VERSION` (and the README marker), commits, tags `v1.2.0`, and pushes
— which triggers the release workflow.
