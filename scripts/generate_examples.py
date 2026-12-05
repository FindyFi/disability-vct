#!/usr/bin/env python3
"""Generate the signed example files in examples/.

For each example <name>, reads examples/sd-jwt-vc/<name>-claims.json (the
credential as flat claims), makes the top-level claims selectively
disclosable, signs the result with a fresh ES256 issuer key and writes:

    sd-jwt-vc/<name>.sd-jwt            the issued SD-JWT (JWT~disclosure~...~)
    sd-jwt-vc/<name>-header.json       decoded JWT header, naming the key with kid
    sd-jwt-vc/<name>-payload.json      decoded JWT payload (with _sd digests)
    sd-jwt-vc/<name>-disclosures.json  decoded disclosures
    <name>-<locale>.svg                the card templates filled with the
                                       example claims, as a wallet shows them

and the trust chain that a verifier resolves for the issuer (rulebook 0.2,
chapter 5), each signed (.jwt) and decoded (.json):

    federation/entity-configuration       the card issuer's Entity Configuration,
                                          publishing the signing key
    federation/subordinate-statement      the trust anchor's Subordinate Statement
                                          about the card issuer, with the metadata
                                          policy that Findynet sets
    federation/trust-anchor-configuration the trust anchor's Entity Configuration

Claims that the type metadata marks "sd": "never" stay visible.

Run:  python3 scripts/generate_examples.py
Requires: pip install cryptography
"""

import base64
import hashlib
import json
import secrets
from pathlib import Path
from xml.sax.saxutils import escape

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = ROOT / "examples"
OUT = EXAMPLES_DIR / "sd-jwt-vc"
ISSUER = "https://edc.example.org"
ISSUER_NAME = "Example Disability Card Authority"
KID = "edc-signing-key-1"
TRUST_ANCHOR = "https://disability-card-issuers.trustregistry.eu"
ORGANIZATION_IDENTIFIER = "NTRFI-1234567-8"
# Claims that stay visible: needed to validate or process the credential.
ALWAYS_VISIBLE = {"iss", "iat", "nbf", "exp", "vct", "vct#integrity", "cnf", "status", "fed"}
SITE = "https://disability.digicredential.eu/"
EXAMPLES = ["european-disability-card"]
PREVIEW_LOCALES = ["en", "fi"]
DAY = 86400


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_json(obj) -> str:
    return b64url(json.dumps(obj, separators=(",", ":"), ensure_ascii=False).encode())


def public_jwk(key: ec.EllipticCurvePrivateKey, **extra) -> dict:
    nums = key.public_key().public_numbers()
    return {
        "kty": "EC",
        "crv": "P-256",
        "x": b64url(nums.x.to_bytes(32, "big")),
        "y": b64url(nums.y.to_bytes(32, "big")),
        **extra,
    }


def sign_es256(key: ec.EllipticCurvePrivateKey, data: bytes) -> bytes:
    r, s = decode_dss_signature(key.sign(data, ec.ECDSA(hashes.SHA256())))
    return r.to_bytes(32, "big") + s.to_bytes(32, "big")


def jws(key: ec.EllipticCurvePrivateKey, header: dict, payload: dict) -> str:
    signing_input = f"{b64url_json(header)}.{b64url_json(payload)}"
    return f"{signing_input}.{b64url(sign_es256(key, signing_input.encode()))}"


def write_json(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


def write_text(path: Path, text: str) -> None:
    path.write_text(text)
    print(f"wrote {path.relative_to(ROOT)}")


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
        write_text(EXAMPLES_DIR / f"{name}-{display['locale']}.svg", svg)


def issue(name: str, issuer_key: ec.EllipticCurvePrivateKey) -> dict:
    claims = json.loads((OUT / f"{name}-claims.json").read_text())
    metadata = type_metadata(claims["vct"])
    holder_key = ec.generate_private_key(ec.SECP256R1())
    visible = ALWAYS_VISIBLE | never_disclosable(metadata)

    payload = {"iss": ISSUER, "fed": ISSUER}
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

    header = {"alg": "ES256", "typ": "dc+sd-jwt", "kid": KID}
    # No Key Binding JWT: SD-JWT ends with "~" after the last disclosure.
    sd_jwt = jws(issuer_key, header, payload) + "".join(f"~{d}" for d in disclosures) + "~"

    write_text(OUT / f"{name}.sd-jwt", sd_jwt + "\n")
    write_json(OUT / f"{name}-header.json", header)
    write_json(OUT / f"{name}-payload.json", payload)
    write_json(OUT / f"{name}-disclosures.json", decoded)
    preview(metadata, claims, name)
    return claims


def statement(key, kid, payload, name):
    """Write a federation entity statement, signed and decoded."""
    out = EXAMPLES_DIR / "federation"
    out.mkdir(exist_ok=True)
    write_json(out / f"{name}.json", payload)
    write_text(out / f"{name}.jwt",
               jws(key, {"alg": "ES256", "typ": "entity-statement+jwt", "kid": kid}, payload) + "\n")


def federation(issuer_key: ec.EllipticCurvePrivateKey, claims: dict) -> None:
    """The trust chain from the card issuer to the trust anchor."""
    iat = claims["iat"]
    issuer_fed_key = ec.generate_private_key(ec.SECP256R1())
    anchor_key = ec.generate_private_key(ec.SECP256R1())
    issuer_fed_jwks = {"keys": [public_jwk(issuer_fed_key, kid="federation-key-1", use="sig", alg="ES256")]}
    anchor_jwks = {"keys": [public_jwk(anchor_key, kid="anchor-key-1", use="sig", alg="ES256")]}

    signing_keys = {"keys": [public_jwk(issuer_key, kid=KID, use="sig", alg="ES256")]}
    credential_issuer = json.loads((EXAMPLES_DIR / "openid-credential-issuer.json").read_text())
    credential_issuer["jwks"] = signing_keys
    statement(issuer_fed_key, "federation-key-1", {
        "iss": ISSUER,
        "sub": ISSUER,
        "iat": iat,
        "exp": iat + DAY,
        "jwks": issuer_fed_jwks,
        "authority_hints": [TRUST_ANCHOR],
        "metadata": {
            "federation_entity": {
                "organization_name": ISSUER_NAME,
                "contacts": ["edc@edc.example.org"],
            },
            "openid_credential_issuer": credential_issuer,
            "vc_issuer": {"jwks": signing_keys},
        },
    }, "entity-configuration")

    statement(anchor_key, "anchor-key-1", {
        "iss": TRUST_ANCHOR,
        "sub": ISSUER,
        "iat": iat,
        "exp": iat + DAY,
        "jwks": issuer_fed_jwks,
        "constraints": {"max_path_length": 0},
        "metadata_policy": {
            "federation_entity": {
                "organization_name": {"value": ISSUER_NAME},
            },
            "openid_credential_issuer": {
                "edc_issuing_country": {"value": claims["issuing_country"]},
                "edc_organization_identifier": {"value": ORGANIZATION_IDENTIFIER},
            },
        },
    }, "subordinate-statement")

    statement(anchor_key, "anchor-key-1", {
        "iss": TRUST_ANCHOR,
        "sub": TRUST_ANCHOR,
        "iat": iat,
        "exp": iat + DAY,
        "jwks": anchor_jwks,
        "metadata": {
            "federation_entity": {
                "organization_name": "Findynet Cooperative",
                "federation_fetch_endpoint": f"{TRUST_ANCHOR}/fetch",
                "federation_list_endpoint": f"{TRUST_ANCHOR}/list",
                "policy_uri": f"{TRUST_ANCHOR}/policy",
            },
        },
    }, "trust-anchor-configuration")


def main():
    issuer_key = ec.generate_private_key(ec.SECP256R1())
    for name in EXAMPLES:
        claims = issue(name, issuer_key)
    federation(issuer_key, claims)


if __name__ == "__main__":
    main()
