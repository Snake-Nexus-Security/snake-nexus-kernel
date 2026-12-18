# Snake Nexus Kernel — Genesis v1.0

**Snake Nexus Security (Pty) Ltd** | Linux systems engineering
**Development preview — not a production kernel release.**

An x86_64 Arch Linux kernel packaging and configuration project based on Linux
7.3.8.arch1. The package name is `linux-nexus`. This project does not claim
ownership of the upstream Linux kernel or Arch Linux packaging.

## Configuration and packaging

- AppArmor support is enabled in the supplied configuration, and AppArmor is
  included in the configured Linux Security Module ordering.
- Package base and package names are branded as `linux-nexus`,
  `linux-nexus-headers` and `linux-nexus-docs`.
- Build-host metadata identifies `nexus-kernel`.
- Upstream source URLs, signature verification configuration, and source
  checksums are retained. The modified x86_64 configuration has updated hashes.
- Legacy package replacement declarations have been removed from the recipe.

The root `config.x86_64` is the recipe's input. The files in `configs/`
are the supplied upstream baseline and generated Genesis configuration; the
latter also records an updated Rust LLVM version.

## Verification

| Check | Status |
| --- | --- |
| Recipe Bash syntax | Checked |
| Recipe configuration SHA-256 and BLAKE2b | Matched supplied metadata |
| Reverse applicability of the submitted local patch | Checked |
| Original file integrity | See SOURCE-SHA256SUMS |
| Three locally built package hashes | Passed in developer's terminal transcript |
| Independent rebuild or binary-to-source provenance | Not verified |
| Boot, runtime AppArmor state and regression tests | Pending |

Run the read-only source check from the repository root:

```sh
python3 scripts/check_source.py
```

This does not source the PKGBUILD, compile, install or boot the kernel.

## Repository contents

- `PKGBUILD`, `.SRCINFO`, `config.x86_64`: supplied local packaging files.
- `nexus-genesis.patch`, `UPSTREAM-COMMIT`: supplied local diff and upstream revision identifier.
- `configs/`: supplied reference configurations.
- `PACKAGE-SHA256SUMS`: developer's checksum records; package files are not included.
- `docs/`: source review and verification boundaries.

The large source tarballs, compiled packages and any signing keys are excluded.
Do not install this preview on a production system; an independent build and
isolated boot validation are prerequisites for release.

## Attribution and licensing

Based on Arch Linux packaging (upstream maintainer attribution retained) and
upstream Linux (GPL-2.0-only, as recorded in the packaging metadata).
The supplied `LICENSE` preserves the Arch Linux contributors' packaging license.
Upstream revision: `3c3f38b334fefd8672a745012aa86a31d6167a27` (as recorded by the developer; not fetched independently).
This repository does not include the full upstream Linux source.

## Contact

Snake Nexus Security (Pty) Ltd
[Company website](https://snakenexussecurity.netlify.app/)
snakenexusdev@gmail.com
