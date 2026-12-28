# Gans

A native macOS menu-bar client for [Ente Auth](https://ente.io/auth/) — your end-to-end
encrypted 2FA codes, one keystroke away. Also available as a native **Linux/Ubuntu**
tray app (see [Linux](#linux)).

> [!IMPORTANT]
> LLM disclosure: This codebase was written with substantial help from large language models: AI coding agents working from the [`AGENTS.md`](AGENTS.md) brief in this repo.

**Version:** <!-- version -->1.6.1<!-- /version -->

![Screenshot](screenshot.png)

## What it does

- **Quick Search** — press the global hotkey (default **⌃⌥Space**) to open a Spotlight-style
  search field anywhere. Type to filter, press **Return**, and Gans **types the current
  code straight into whatever field had focus**.
- **Menu bar** — click the key icon to see every entry with its live code; click an entry
  to copy the code to the clipboard.

## Permissions

- **Accessibility** — required *only* to type/paste a code into another app from Quick
  Search. Copying from the menu needs nothing. Grant it in Settings.
- The global hotkey uses Carbon and needs no special permission.

## Install

Download the latest `.dmg` (macOS), `.deb`, `.rpm` or `.flatpak` (Linux) from
[Releases](https://github.com/L-K-M/Gans/releases/latest). The macOS
app is **unsigned** (no Developer ID / notarization), so on first launch run 
`xattr -dr com.apple.quarantine /Applications/Gans.app`

## Linux

The Linux port lives in [`linux/`](linux/) and ships as an architecture-independent
`.deb` and `.rpm` on the same [Releases](https://github.com/L-K-M/Gans/releases/latest) page:

```bash
sudo apt install ./gans_<version>_all.deb                              # Ubuntu, Debian
sudo dnf install ./gans-<version>-1.noarch.rpm                         # Fedora
sudo zypper install --allow-unsigned-rpm ./gans-<version>-1.noarch.rpm # openSUSE
```

Tray menu, Quick Search with **Ctrl+Alt+Space**, app lock, and the same end-to-end
encryption through libsodium. Codes are typed on X11 and copied on Wayland. Details, permissions per
desktop, and building from source: [linux/README.md](linux/README.md).

## Build

```bash
# Requires Xcode 16.2+. Swift packages (swift-sodium, BigInt, Keycap, Updraft) resolve automatically.
xcodebuild -project Gans.xcodeproj -scheme Gans -destination 'platform=macOS' build

# or an incremental Release build that reveals the product in Finder:
./scripts/build.sh

# --clean resets the wedged Swift Build service and does a full clean rebuild:
./scripts/build.sh --clean
```

## Dependencies

- [swift-sodium](https://github.com/jedisct1/swift-sodium) (ISC) — libsodium (ISC; Argon2id,
  secretbox, sealed box, secretstream). Gans uses the `Clibsodium` C API directly.
- [attaswift/BigInt](https://github.com/attaswift/BigInt) (MIT) — big-integer math for SRP-6a.
- [Keycap](https://github.com/L-K-M/Keycap) (Unlicense) — first-party shared global-hotkey
  registration, the key-combo model, display strings and the shortcut recorder; pinned by
  tag up to the next minor.
- [Updraft](https://github.com/L-K-M/Updraft) (Unlicense) — first-party shared GitHub
  release checker (scheduling, persisted choices, alerts); pinned by tag up to the next
  minor.

## Releasing

```bash
scripts/release.sh 1.2.0 --push    # bump version, tag v1.2.0, push → CI builds & publishes
```

See [CICD.md](CICD.md) for the pipeline.

## License

Gans's own code is released under the [Unlicense](LICENSE). The builds bundle third-party
code that keeps its own licenses: the macOS app bundles libsodium and swift-sodium (ISC),
BigInt (MIT), Keycap (Unlicense) and Updraft (Unlicense); the Flatpak bundles python-xlib
(LGPL-2.1-or-later), PyNaCl, SecretStorage and their dependencies, with the OpenSSL,
libsodium, libffi, Rust crate and Rust standard library code compiled into their wheels.
The `.deb` bundles no third-party code: its Python dependencies come from distribution
packages. The notices ship inside each artifact:

- macOS: `Gans.app/Contents/Resources/Third-Party-Notices.txt` (Settings > License
  opens it)
- Flatpak: `/app/share/doc/gans/Third-Party-Notices.txt` and `Rust-Licenses.html`

python-xlib is pure Python and ships as source in `/app/python-deps`, where it can be
replaced; upstream is <https://github.com/python-xlib/python-xlib>.