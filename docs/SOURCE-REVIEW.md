# Source review

The supplied archive was inspected without sourcing its recipe or executing
any kernel code. The root recipe and metadata, patch, upstream revision record,
license, baseline and generated configuration, and package checksum list are
preserved byte-for-byte. Only repository documentation, version metadata,
ignore rules and a static checker are newly authored.

The exact three-file patch modifies `.SRCINFO`, `PKGBUILD` and `config.x86_64`.
The recipe input differs from the baseline by its LSM list; the generated Genesis
configuration additionally records a Rust LLVM version change. This is
configuration and packaging work, not an original kernel implementation.

The supplied PKGBUILD passed `bash -n`. Its root configuration matches both
the recorded SHA-256 and BLAKE2b hashes in the supplied packaging metadata.
The reverse patch passed a Git applicability check against the supplied files.
No actual upstream commit was fetched and no source archives or package
binaries were supplied for independent verification. The developer reported
successful SHA-256 checks for all three built packages.

Before publishing binaries or recommending installation: review the upstream
source version and corresponding-source obligations, obtain and verify source
signatures, reproduce the build in an isolated environment, boot-test in a VM
with the stock kernel available, and verify the active LSM list and AppArmor
policy enforcement. Hardware and regression testing remain pending.

No private signing material was included. The configuration references the
normal relative signing-key path; this reference is not itself a signing key.
