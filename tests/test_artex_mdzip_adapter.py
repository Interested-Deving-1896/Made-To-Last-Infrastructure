"""Synthetic offline tests for the ARTEX md-zip adapter."""
import hashlib
import json
import pathlib
import struct
import tempfile
import unittest
import warnings
import zipfile

from mtli.adapters.artex.mdzip import ArtexExportError, verify_mdzip


def _archive(
    path, include_binding=True, finding_dir="7", binding_dir="11",
    manifest_binding_id=None, tamper=False, nested_depth=0,
):
    request = b"GET /health HTTP/1.1\r\nHost: example.invalid\r\n"
    response = b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\n"
    req_head = "GET /health HTTP/1.1\r\nHost: example.invalid\r\n"
    resp_head = "HTTP/1.1 200 OK\r\nContent-Length: 2\r\n"
    snapshot_id = "a" * 64
    nested = None
    for _ in range(nested_depth):
        nested = [nested]
    manifest = {
        "id": manifest_binding_id or binding_dir,
        "finding_id": finding_dir,
        "snapshot_id": snapshot_id,
        "role": "proof",
        "note": "synthetic fixture",
        "position": 0,
        "created_at": "2026-01-01T00:00:00Z",
        "nested_fixture": nested,
        "snapshot": {
            "id": snapshot_id,
            "source_traffic_id": "synthetic-traffic",
            "captured_at": 1767225600,
            "url": "https://example.invalid/health",
            "method": "GET",
            "status": 200,
            "content_type": "text/plain",
            "req_head": req_head,
            "resp_head": resp_head,
            "req_hash": hashlib.sha256(request).hexdigest(),
            "resp_hash": hashlib.sha256(response).hexdigest(),
            "req_len": len(request),
            "resp_len": len(response),
            "created_at": "2026-01-01T00:00:00Z",
        },
    }
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("finding-7.md", "# Synthetic finding\n")
        if include_binding:
            prefix = f"evidence/{finding_dir}/{binding_dir}/"
            archive.writestr(prefix + "manifest.json", json.dumps(manifest))
            archive.writestr(prefix + "request.bin", b"tampered" if tamper else request)
            archive.writestr(prefix + "response.bin", response)
            archive.writestr(prefix + "request.http", req_head.rstrip("\r\n").encode() + b"\n\n" + request)
            archive.writestr(prefix + "response.http", resp_head.rstrip("\r\n").encode() + b"\n\n" + response)


class ArtexMdzipAdapterTests(unittest.TestCase):
    def test_verifies_synthetic_binding_and_external_pin(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "export.zip"
            _archive(path)
            result = verify_mdzip(path)
            self.assertEqual(result["outcome"], "pass")
            self.assertEqual(result["bindings_checked"], 1)
            pinned = verify_mdzip(path, expected_sha256=result["archive_sha256"])
            self.assertEqual(pinned["pin"], "matched")

    def test_rejects_body_digest_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "export.zip"
            _archive(path, tamper=True)
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path)

    def test_rejects_directory_manifest_id_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "export.zip"
            _archive(path, binding_dir="12", manifest_binding_id="11")
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path)

    def test_report_only_archive_is_distinct_from_verified_bindings(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "report-only.zip"
            _archive(path, include_binding=False)
            result = verify_mdzip(path)
            self.assertEqual(result["outcome"], "no-bound-traffic")
            self.assertEqual(result["bindings_checked"], 0)

    def test_rejects_duplicate_archive_members(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "duplicate.zip"
            _archive(path, include_binding=False)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                with zipfile.ZipFile(path, "a") as archive:
                    archive.writestr("finding-7.md", "duplicate")
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path)

    def test_rejects_parent_traversal_member(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "traversal.zip"
            _archive(path, include_binding=False)
            with zipfile.ZipFile(path, "a") as archive:
                archive.writestr("../outside.txt", "not extracted")
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path)

    def test_rejects_excessive_manifest_json_depth(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "deep.zip"
            _archive(path, nested_depth=12)
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path, limits={"max_json_depth": 8})


    def test_rejects_duplicate_manifest_json_keys(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "duplicate-key.zip"
            _archive(path)
            replacement = pathlib.Path(directory) / "replacement.zip"
            with zipfile.ZipFile(path, "r") as source, zipfile.ZipFile(replacement, "w") as target:
                for info in source.infolist():
                    data = source.read(info.filename)
                    if info.filename.endswith("manifest.json"):
                        data = data.replace(b'"role": "proof"', b'"role": "proof", "role": "forged"')
                    target.writestr(info.filename, data)
            with self.assertRaises(ArtexExportError):
                verify_mdzip(replacement)

    def test_rejects_incomplete_binding_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "missing-member.zip"
            _archive(path)
            replacement = pathlib.Path(directory) / "incomplete.zip"
            with zipfile.ZipFile(path, "r") as source, zipfile.ZipFile(replacement, "w") as target:
                for info in source.infolist():
                    if info.filename.endswith("response.http"):
                        continue
                    target.writestr(info.filename, source.read(info.filename))
            with self.assertRaises(ArtexExportError):
                verify_mdzip(replacement)

    def test_rejects_rendered_header_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "header-mismatch.zip"
            _archive(path)
            replacement = pathlib.Path(directory) / "mismatch.zip"
            with zipfile.ZipFile(path, "r") as source, zipfile.ZipFile(replacement, "w") as target:
                for info in source.infolist():
                    data = source.read(info.filename)
                    if info.filename.endswith("request.http"):
                        data = data.replace(b"Host: example.invalid", b"Host: attacker.invalid")
                    target.writestr(info.filename, data)
            with self.assertRaises(ArtexExportError):
                verify_mdzip(replacement)

    def test_enforces_entry_count_limit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "too-many-entries.zip"
            _archive(path)
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path, limits={"max_entries": 2})

    def test_enforces_archive_byte_limit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "too-large.zip"
            _archive(path, include_binding=False)
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path, limits={"max_archive_bytes": 8})


    def test_rejects_corrupt_zip_member_crc(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "corrupt-crc.zip"
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED) as archive:
                archive.writestr("finding-7.md", b"# Synthetic CRC fixture\\n")
            raw = bytearray(path.read_bytes())
            filename_length, extra_length = struct.unpack_from("<HH", raw, 26)
            data_offset = 30 + filename_length + extra_length
            raw[data_offset] ^= 0x01
            path.write_bytes(raw)
            with self.assertRaises(ArtexExportError):
                verify_mdzip(path)


if __name__ == "__main__":
    unittest.main()
