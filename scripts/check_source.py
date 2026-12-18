#!/usr/bin/env python3
"""Validate supplied source bytes and packaging metadata without building."""
from pathlib import Path
import hashlib
import re
import subprocess

root = Path(__file__).resolve().parents[1]
manifest = root / "SOURCE-SHA256SUMS"
count = 0
for line in manifest.read_text().splitlines():
    expected, name = line.split("  ", 1)
    path = root / name
    if not path.resolve().is_relative_to(root) or not path.is_file():
        raise SystemExit(f"FAIL: invalid manifest entry {name}")
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise SystemExit(f"FAIL: source hash mismatch: {name}")
    count += 1

cfg = (root / "config.x86_64").read_bytes()
expected = {
    "sha256sums_x86_64": hashlib.sha256(cfg).hexdigest(),
    "b2sums_x86_64": hashlib.blake2b(cfg).hexdigest(),
}
meta = (root / ".SRCINFO").read_text()
recipe = (root / "PKGBUILD").read_text()
for key, digest in expected.items():
    if not re.search(r"^\s*" + key + r" = " + digest + r"$", meta, re.M):
        raise SystemExit(f"FAIL: {key} does not match .SRCINFO")
    if f"{key}=('{digest}')" not in recipe:
        raise SystemExit(f"FAIL: {key} does not match PKGBUILD")
assert b"CONFIG_SECURITY_APPARMOR=y\n" in cfg
assert b'CONFIG_LSM="landlock,lockdown,yama,integrity,apparmor,bpf"' in cfg

subprocess.run(["bash", "-n", str(root / "PKGBUILD")], check=True)
subprocess.run(["git", "apply", "--check", "--reverse", "nexus-genesis.patch"],
               cwd=root, check=True)
print(f"PASS: {count} original files; recipe syntax, config hashes and patch checked.")
print("No recipe sourced, kernel built, package installed or runtime test performed.")
