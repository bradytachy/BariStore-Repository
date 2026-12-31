"""Reproduce the signed App Picks 1.2.0 archive offline from its exact source."""
import argparse
import base64
import hashlib
import io
import json
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent
MANIFEST = "6b2cc9ec2b86db563fc149ee10f35016325f1b2ab8b3b2a4cd6d2e337ead6229"
FINGERPRINT = "3fdc47ff1ba881574c0d762ce998ff8bfc0f6d80a2458e2fff108e1c5b2db82f"
PACKAGE = "d818a31a0f26291384fec900ba229b857460a0ed67670d6f30e8b4ff3d5b0002"


def require_hash(data, expected, label):
    if hashlib.sha256(data).hexdigest() != expected:
        raise SystemExit(f"Unexpected SHA-256 for {label}")


def build(verify_signature=False):
    source = (HERE / "module.json").read_bytes()
    signature = (HERE / "signature.json").read_bytes()
    require_hash(source, MANIFEST, "module.json")
    record = json.loads(signature)
    pubkey = base64.b64decode(record["key"], validate=True)
    require_hash(pubkey, FINGERPRINT, "publisher")
    if verify_signature:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        Ed25519PublicKey.from_public_bytes(pubkey).verify(
            base64.b64decode(record["signature"], validate=True), source
        )
        print("Ed25519 signature verified")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as archive:
        for name, data in (("module.json", source), ("signature.json", signature)):
            entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 0
            archive.writestr(entry, data, compress_type=zipfile.ZIP_STORED)
    output = buf.getvalue()
    require_hash(output, PACKAGE, "rebuilt archive")
    return output


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify-signature", action="store_true",
                     help="Check Ed25519 with the optional cryptography package")
    cli.add_argument("--compare", type=Path, help="Compare with a downloaded .bsm")
    cli.add_argument("--output", type=Path, help="Write to a new file")
    args = cli.parse_args()
    data = build(args.verify_signature)
    if args.compare:
        if args.compare.read_bytes() != data:
            raise SystemExit("Downloaded archive differs")
        print("Downloaded archive matches byte for byte")
    if args.output:
        with args.output.open("xb") as file:
            file.write(data)
    print("SHA-256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
