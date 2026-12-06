#!/usr/bin/env python3
"""Check every generated package and index, plus local website links."""
import bz2
import gzip
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urlparse
from build import ROOT, parse_index, validate_records


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []
    def handle_starttag(self, tag, attrs):
        self.values.extend(value for key, value in attrs if key in ("href", "src"))


def verify(root=ROOT):
    root = Path(root)
    site = root / "site"
    data = (site / "Packages").read_bytes()
    assert gzip.decompress((site / "Packages.gz").read_bytes()) == data
    assert bz2.decompress((site / "Packages.bz2").read_bytes()) == data
    records = parse_index(data.decode())
    validate_records(site, records, package_dir="debs")
    assert json.loads((site / "catalog.json").read_text()) == records
    assert (site / "CydiaIcon.png").read_bytes() == (root / "assets/CydiaIcon.png").read_bytes()
    for record in records:
        original = root / "packages" / record["Filename"].removeprefix("debs/")
        assert (site / record["Filename"]).read_bytes() == original.read_bytes()
    def verify_release(release_path, base_dir, expected_checks):
        algorithm, checks = None, 0
        for line in release_path.read_text().splitlines():
            if line in ("MD5Sum:", "SHA1:", "SHA256:"):
                algorithm = {"MD5Sum:": "md5", "SHA1:": "sha1", "SHA256:": "sha256"}[line]
            elif line.startswith(" "):
                checksum, size, name = line.split()
                body = (base_dir / name).read_bytes()
                assert int(size) == len(body) and checksum == hashlib.new(algorithm, body).hexdigest()
                checks += 1
        assert checks == expected_checks

    verify_release(site / "Release", site, 9)
    architectures = sorted({r["Architecture"] for r in records if r["Architecture"] != "all"})
    assert architectures
    for architecture in architectures:
        index_dir = site / "dists" / "stable" / "main" / f"binary-{architecture}"
        index_data = (index_dir / "Packages").read_bytes()
        assert gzip.decompress((index_dir / "Packages.gz").read_bytes()) == index_data
        assert bz2.decompress((index_dir / "Packages.bz2").read_bytes()) == index_data
        expected = [r for r in records if r["Architecture"] in (architecture, "all")]
        expected_data = ("\n".join("".join(f"{key}: {value}\n" for key, value in record.items()) for record in expected) + "\n").encode()
        assert index_data == expected_data
    verify_release(site / "dists" / "stable" / "Release", site / "dists" / "stable", 9 * len(architectures))
    links = Links()
    links.feed((site / "index.html").read_text())
    for value in links.values:
        url = urlparse(value)
        if url.scheme:
            assert url.scheme in ("http", "https")
            continue
        path = (site / unquote(url.path)).resolve()
        assert path.is_relative_to(site.resolve()) and path.is_file(), value
    print(f"PASS: {len(records)} package records, payload hashes, compressed indexes, Release checksums, and website links")


if __name__ == "__main__":
    verify()
