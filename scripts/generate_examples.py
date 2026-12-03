#!/usr/bin/env python3
"""Generate the signed SD-JWT VC example files in examples/.

For each example <name>, reads examples/sd-jwt-vc/<name>-claims.json (the
credential as flat claims), makes the top-level claims selectively
disclosable, signs the result with a fresh ES256 issuer key and a
self-signed example certificate, and writes:

    sd-jwt-vc/<name>.sd-jwt            the issued SD-JWT (JWT~disclosure~...~)
    sd-jwt-vc/<name>-header.json       decoded JWT header, with the certificate in x5c
    sd-jwt-vc/<name>-payload.json      decoded JWT payload (with _sd digests)
    sd-jwt-vc/<name>-disclosures.json  decoded disclosures
    issuer-certificate.pem             the example issuer certificate
    card-<locale>.svg                  the card templates filled with the
                                       example claims, as a wallet shows them

Claims that the type metadata marks "sd": "never" stay visible.

Run:  python3 scripts/generate_examples.py
Requires: pip install cryptography
"""

import base64
import datetime
import hashlib
import json
import secrets
from pathlib import Path
from xml.sax.saxutils import escape

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature
from cryptography.x509.oid import NameOID

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = ROOT / "examples"
OUT = EXAMPLES_DIR / "sd-jwt-vc"
ISSUER = "https://edc.example.org"
ISSUER_NAME = "Example Disability Card Authority"
# Claims that stay visible: needed to validate or process the credential.
ALWAYS_VISIBLE = {"iss", "iat", "nbf", "exp", "vct", "vct#integrity", "cnf", "status"}
SITE = "https://disability.digicredential.eu/"
EXAMPLES = ["european-disability-card"]
PREVIEW_LOCALES = ["en", "fi"]


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_json(obj) -> str:
    return b64url(json.dumps(obj, separators=(",", ":"), ensure_ascii=False).encode())


def public_jwk(key: ec.EllipticCurvePrivateKey) -> dict:
    nums = key.public_key().public_numbers()
    return {
        "kty": "EC",
        "crv": "P-256",
        "x": b64url(nums.x.to_bytes(32, "big")),
        "y": b64url(nums.y.to_bytes(32, "big")),
    }


def sign_es256(key: ec.EllipticCurvePrivateKey, data: bytes) -> bytes:
    r, s = decode_dss_signature(key.sign(data, ec.ECDSA(hashes.SHA256())))
    return r.to_bytes(32, "big") + s.to_bytes(32, "big")


def write_json(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


def example_certificate(key: ec.EllipticCurvePrivateKey) -> x509.Certificate:
    """A self-signed certificate standing in for the issuer's QSealC."""
    name = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "FI"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, ISSUER_NAME),
        x509.NameAttribute(NameOID.COMMON_NAME, ISSUER_NAME),
    ])
    return (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc))
        .not_valid_after(datetime.datetime(2031, 12, 31, tzinfo=datetime.timezone.utc))
        .add_extension(x509.SubjectAlternativeName([x509.UniformResourceIdentifier(ISSUER)]), critical=False)
        .add_extension(x509.KeyUsage(
            digital_signature=True, content_commitment=False, key_encipherment=False,
            data_encipherment=False, key_agreement=False, key_cert_sign=False,
            crl_sign=False, encipher_only=False, decipher_only=False), critical=True)
        .sign(key, hashes.SHA256())
    )


def type_metadata(vct: str) -> dict:
    return json.loads((ROOT / vct[len(SITE):]).read_text())


def never_disclosable(metadata: dict) -> set:
    """Top-level claims that the type metadata marks "sd": "never"."""
    return {
        c["path"][0] for c in metadata.get("claims", [])
        if c.get("sd") == "never" and len(c["path"]) == 1
    }


def preview(metadata: dict, claims: dict, name: str) -> None:
    """Fill the card templates with the claims, as a wallet would."""
    for display in metadata["display"]:
        if display["locale"] not in PREVIEW_LOCALES:
            continue
        uri = display["rendering"]["svg_templates"][0]["uri"]
        svg = (ROOT / uri[len(SITE):]).read_text()
        for claim in metadata["claims"]:
            if "svg_id" in claim:
                value = claims.get(claim["path"][0], "")
                svg = svg.replace("{{" + claim["svg_id"] + "}}", escape(str(value)))
        path = EXAMPLES_DIR / f"{name}-{display['locale']}.svg"
        path.write_text(svg)
        print(f"wrote {path.relative_to(ROOT)}")


def issue(name: str, issuer_key: ec.EllipticCurvePrivateKey, certificate: x509.Certificate) -> None:
    claims = json.loads((OUT / f"{name}-claims.json").read_text())
    metadata = type_metadata(claims["vct"])
    holder_key = ec.generate_private_key(ec.SECP256R1())
    visible = ALWAYS_VISIBLE | never_disclosable(metadata)

    payload = {"iss": ISSUER}
    payload.update({k: v for k, v in claims.items() if k in visible})
    payload["cnf"] = {"jwk": public_jwk(holder_key)}

    disclosures, decoded = [], []
    for claim, value in claims.items():
        if claim in visible:
            continue
        disclosure = [b64url(secrets.token_bytes(16)), claim, value]
        encoded = b64url_json(disclosure)
        disclosures.append(encoded)
        decoded.append({
            "digest": b64url(hashlib.sha256(encoded.encode("ascii")).digest()),
            "disclosure": encoded,
            "contents": disclosure,
        })
    payload["_sd"] = sorted(d["digest"] for d in decoded)
    payload["_sd_alg"] = "sha-256"

    der = certificate.public_bytes(serialization.Encoding.DER)
    header = {"alg": "ES256", "typ": "dc+sd-jwt", "x5c": [base64.b64encode(der).decode()]}
    signing_input = f"{b64url_json(header)}.{b64url_json(payload)}"
    jwt = f"{signing_input}.{b64url(sign_es256(issuer_key, signing_input.encode()))}"
    # No Key Binding JWT: SD-JWT ends with "~" after the last disclosure.
    sd_jwt = jwt + "".join(f"~{d}" for d in disclosures) + "~"

    (OUT / f"{name}.sd-jwt").write_text(sd_jwt + "\n")
    print(f"wrote {(OUT / f'{name}.sd-jwt').relative_to(ROOT)}")
    write_json(OUT / f"{name}-header.json", header)
    write_json(OUT / f"{name}-payload.json", payload)
    write_json(OUT / f"{name}-disclosures.json", decoded)
    preview(metadata, claims, name)


def main():
    issuer_key = ec.generate_private_key(ec.SECP256R1())
    certificate = example_certificate(issuer_key)
    for name in EXAMPLES:
        issue(name, issuer_key, certificate)
    pem = EXAMPLES_DIR / "issuer-certificate.pem"
    pem.write_bytes(certificate.public_bytes(serialization.Encoding.PEM))
    print(f"wrote {pem.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
