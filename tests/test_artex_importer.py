"""Offline tests for the ARTEX metadata-only evidence importer."""
import hashlib
import json
import pathlib
import tempfile
import unittest
import zipfile

from jsonschema import Draft202012Validator

from mtli.adapters.artex.importer import import_mdzip_metadata
from mtli.adapters.artex.mdzip import ArtexExportError


def make_archive(path, with_binding=True):
    request = b"GET /private HTTP/1.1\r\nAuthorization: Bearer secret\r\n"
    response = b"HTTP/1.1 200 OK\r\nSet-Cookie: private=secret\r\n"
    req_head = "GET /private HTTP/1.1\r\nAuthorization: Bearer secret\r\n"
    resp_head = "HTTP/1.1 200 OK\r\nSet-Cookie: private=secret\r\n"
    snapshot_id = "a" * 64
    manifest = {
        "id": "11", "finding_id": "7", "snapshot_id": snapshot_id,
        "role": "proof", "position": 0,
        "snapshot": {
            "id": snapshot_id, "captured_at": 1767225600,
            "url": "https://user:password@example.invalid/private?token=secret",
            "method": "GET", "status": 200, "content_type": "text/plain",
            "req_head": req_head, "resp_head": resp_head,
            "req_hash": hashlib.sha256(request).hexdigest(),
            "resp_hash": hashlib.sha256(response).hexdigest(),
            "req_len": len(request), "resp_len": len(response),
        },
    }
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("finding-7.md", "# Secret report body")
        if with_binding:
            prefix = "evidence/7/11/"
            archive.writestr(prefix + "manifest.json", json.dumps(manifest))
            archive.writestr(prefix + "request.bin", request)
            archive.writestr(prefix + "response.bin", response)
            archive.writestr(prefix + "request.http", req_head.rstrip("\r\n").encode() + b"\n\n" + request)
            archive.writestr(prefix + "response.http", resp_head.rstrip("\r\n").encode() + b"\n\n" + response)


class ArtexImporterTests(unittest.TestCase):
    def test_imports_verified_metadata_without_sensitive_payloads(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "evidence.zip"
            make_archive(path)
            envelope = import_mdzip_metadata(path)
            schema_path = pathlib.Path(__file__).parents[1] / "schemas" / "artex-evidence-envelope.schema.json"
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            Draft202012Validator(schema).validate(envelope)
            self.assertEqual(envelope["source"]["verification_outcome"], "pass")
            self.assertEqual(envelope["source"]["verification_profile"], "mtli-mdzip-subset-v1")
            self.assertEqual(envelope["source"]["upstream_verifier_parity"], "not-established")
            self.assertEqual(envelope["summary"], {"report_count": 1, "binding_count": 1})
            self.assertEqual(envelope["privacy"]["mode"], "metadata-only")
            serialized = json.dumps(envelope)
            for secret in ("Bearer secret", "Set-Cookie", "user:password", "token=secret", "Secret report body", "/private"):
                self.assertNotIn(secret, serialized)
            binding = envelope["evidence_bindings"][0]
            self.assertEqual(binding["request_body_bytes"], len(b"GET /private HTTP/1.1\r\nAuthorization: Bearer secret\r\n"))
            self.assertNotIn("url", binding)

    def test_rejects_mismatched_external_archive_pin(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "evidence.zip"
            make_archive(path)
            with self.assertRaises(ArtexExportError):
                import_mdzip_metadata(path, expected_sha256="0" * 64)

    def test_report_only_archive_normalizes_without_bindings(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "report.zip"
            make_archive(path, with_binding=False)
            envelope = import_mdzip_metadata(path)
            self.assertEqual(envelope["source"]["verification_outcome"], "no-bound-traffic")
            self.assertEqual(envelope["summary"]["binding_count"], 0)


if __name__ == "__main__":
    unittest.main()
