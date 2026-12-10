# European Disability Card as an SD-JWT VC

This repository publishes a draft SD-JWT VC Type Metadata and [Attestation Rulebook](#attestation-rulebook) for issuing the European Disability Card of [Directive (EU) 2024/2841](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202402841) to EUDI Wallets as an [IETF SD-JWT VC](https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/) (`dc+sd-jwt`):

```text
https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json
```

The European Disability Card is proof of a disability status recognised by the holder's Member State of residence. Every Member State recognises it, and a holder visiting another Member State gets the same special conditions, such as reduced fares or free entry, as that Member State offers its own persons with disabilities. The Directive requires the physical card, in the format of its Annex I, and an accessible digital version once the Commission has set its technical specifications (Article 7(5)).

**This is a draft, version 0.2.** It isn't the digital version that the European Commission will set by implementing acts under Article 9 of the Directive, and it doesn't prejudge them. It uses the data set that the Directive and the Commission's [Delegated Regulation](https://data.consilium.europa.eu/doc/document/ST-11772-2026-INIT/en/pdf) on the card's QR code already fix, so that the card and its digital version carry the same data.

![The example card in English, as a wallet shows it](examples/european-disability-card-en.svg)

## Claims

The claims are the data fields of Annex I to the Directive, and nothing else: the digital version "shall not contain more personal data than those provided for the physical version" (Article 7(5)). The names are those of the EU PID in SD-JWT VC, so that a verifier can compare them with a PID.

| Claim | Annex I | Example | `sd` |
| --- | --- | --- | --- |
| `given_name` | the forename of the card holder | `Alexandra Maria` (mandatory) | `allowed` |
| `family_name` | the surname of the card holder | `Example` (mandatory) | `allowed` |
| `birthdate` | the date of birth of the card holder | `1985-04-23` (mandatory) | `allowed` |
| `picture` | a picture of the card holder | `data:image/jpeg;base64,…` (if the card has one) | `allowed` |
| `document_number` | the serial or file number of the card | `EDC0042117` (mandatory) | `allowed` |
| `date_of_issuance` | the date of issuance | `2026-11-16` (mandatory) | `never` |
| `date_of_expiry` | the date of expiry | `2031-11-15` (mandatory) | `never` |
| `issuing_country` | the country code in the circle of 12 stars | `FI` (ISO 3166-1 alpha-2, mandatory) | `never` |
| `assistance` | the optional letter 'A' | `A`, the only value | `allowed` |
| `issuing_authority` | (reverse side) | `Example Disability Card Authority` | `allowed` |

The `sd` column is the type metadata's `sd`: `allowed` claims can be selectively disclosed, `never` claims are always shown. A museum can then check that the holder has a valid card from any Member State and that it is theirs, by the picture, without learning their name. Until the Directive applies, a card may have no picture, and then neither has its digital version: it can't carry more data than the card. The letter 'A' says that the holder can be accompanied by personal assistants or assistance animals, or has an increased need for support; the holder discloses it where it matters.

The attestation never contains the type or degree of the disability, a diagnosis or other health data. `iss`, `iat`, `exp`, `cnf`, `status` and `vct` are visible as usual. `exp` is no later than the end of `date_of_expiry`, and `status` refers to a [Token Status List](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/), because the issuer can withdraw a card. The [rulebook](#attestation-rulebook) has the rules.

## Card templates

The type metadata gives the name, description and claim labels in the 24 official languages of the EU, and a card template per language. Each template draws the front side of the card of Annex I: dark blue and light blue, the country code in the circle of 12 stars, *European Disability Card* in English and in the template's language, the same words in braille, the letter 'A', and the six data fields labelled in both languages, as on the card. The card's name in each language is the one in the Directive's language versions.

| Placeholder | Claim |
| --- | --- |
| `{{issuing_country}}` | `issuing_country` |
| `{{given_name}}` | `given_name` |
| `{{family_name}}` | `family_name` |
| `{{birthdate}}` | `birthdate` |
| `{{document_number}}` | `document_number` |
| `{{date_of_issuance}}` | `date_of_issuance` |
| `{{date_of_expiry}}` | `date_of_expiry` |
| `{{assistance}}` | `assistance` |

The picture area shows a silhouette: SD-JWT VC allows placeholders only in text, so the wallet shows `picture`, if present, beside the card. Each template has a title and a description for screen readers. The templates are [`templates/svg/EuropeanDisabilityCard_v1_<locale>.svg`](templates/svg/), for example [English](templates/svg/EuropeanDisabilityCard_v1_en.svg) and [Finnish](templates/svg/EuropeanDisabilityCard_v1_fi.svg); [`examples/european-disability-card-fi.svg`](examples/european-disability-card-fi.svg) is the Finnish one filled with the example claims.

## Issuing a card

The issuer is the card issuer: the authority or body that a Member State designates to issue the physical card, or a body acting on its behalf. Some card issuers, such as foundations, are neither qualified trust service providers nor public sector bodies, so the [rulebook](#attestation-rulebook) specifies the credential as a non-qualified electronic attestation of attributes, with trust through an [OpenID Federation](https://openid.net/specs/openid-federation-1_0.html). Its trust anchor, `https://disability-card-issuers.trustregistry.eu`, operated by Findynet Cooperative, admits the card issuers that show their government's authorisation, so its members are the list of authorised card issuers until the Commission's list replaces it.

1. Apply to Findynet Cooperative with your government's authorisation, that you are the card issuer in your country. Findynet verifies it and publishes a [Subordinate Statement](examples/federation/subordinate-statement.json) about you, which sets your legal name, your country and your organisation identifier.
2. Publish an [Entity Configuration](examples/federation/entity-configuration.json) at `/.well-known/openid-federation`, with the trust anchor in `authority_hints` and your signing key in `metadata.openid_credential_issuer.jwks`.
3. Sign the claims as an SD-JWT with `"typ": "dc+sd-jwt"`, the key's `kid` in the header, `"vct"` set to the URL above and `"vct#integrity"` pinning it. Add `fed`, your Entity Identifier.
4. Bind the credential to the wallet's key (`cnf`) and make it revocable (`status`).
5. Offer it over [OpenID4VCI](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html) with a `dc+sd-jwt` credential configuration ([example](examples/openid-credential-issuer.json)).

Verifiers resolve a trust chain from you to the trust anchor ([its Entity Configuration](examples/federation/trust-anchor-configuration.json)), take your key from the resolved metadata, and check that your country is the credential's `issuing_country`.

This isn't yet [HAIP](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html)-compliant: HAIP requires the issuer's certificate chain in an `x5c` header. Every card issuer will need a qualified electronic seal certificate (QSealC) anyway, to seal the QR code on the physical card. An issuer that has one can already sign with its key and add `x5c`, which makes the credential HAIP-compliant and verifiable against the EU trusted lists, with the same `vct` and claims. Once the Commission's list of card issuers is available, a later rulebook version will require `x5c`, and that list will replace the federation. The rulebook's section 5.6 describes the transition.

## Example credential

All of the example files are in [`examples/`](examples/). The claims before signing are [`european-disability-card-claims.json`](examples/sd-jwt-vc/european-disability-card-claims.json), here with the picture shortened:

```json
{
  "vct": "https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json",
  "vct#integrity": "sha256-…",
  "iat": 1794819600,
  "exp": 1952553599,
  "status": {
    "status_list": { "idx": 2087, "uri": "https://edc.example.org/status/1" }
  },
  "given_name": "Alexandra Maria",
  "family_name": "Example",
  "birthdate": "1985-04-23",
  "picture": "data:image/jpeg;base64,/9j/4AAQ…",
  "document_number": "EDC0042117",
  "date_of_issuance": "2026-11-16",
  "date_of_expiry": "2031-11-15",
  "issuing_country": "FI",
  "issuing_authority": "Example Disability Card Authority",
  "assistance": "A"
}
```

The issuer signs them as an SD-JWT. The JWT header ([`european-disability-card-header.json`](examples/sd-jwt-vc/european-disability-card-header.json)) names the signing key that the issuer's [Entity Configuration](examples/entity-configuration.json) publishes:

```json
{
  "alg": "ES256",
  "typ": "dc+sd-jwt",
  "kid": "edc-signing-key-1"
}
```

The JWT payload ([`european-disability-card-payload.json`](examples/sd-jwt-vc/european-disability-card-payload.json)) keeps the `never` claims and the metadata visible. The others are digests in `_sd`, and the disclosures ([`european-disability-card-disclosures.json`](examples/sd-jwt-vc/european-disability-card-disclosures.json)) follow the JWT in the issued credential, [`european-disability-card.sd-jwt`](examples/sd-jwt-vc/european-disability-card.sd-jwt). You can paste it into [sdjwt.info](https://www.sdjwt.info/) to decode it.

## Requesting a card

A verifier asks for the card over [OpenID4VP](https://openid.net/specs/openid-4-verifiable-presentations-1_0.html) with a [DCQL](https://openid.net/specs/openid-4-verifiable-presentations-1_0.html#name-digital-credentials-query-l) query. This one ([`dcql-query.json`](examples/dcql-query.json)) asks for the expiry date, the issuing country, the picture and the letter 'A', or the same without the 'A' if the card has none. It asks for the holder's name instead of the picture only if the card has no picture:

```json
{
  "credentials": [
    {
      "id": "european_disability_card",
      "format": "dc+sd-jwt",
      "meta": {
        "vct_values": ["https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json"]
      },
      "claims": [
        { "id": "expiry", "path": ["date_of_expiry"] },
        { "id": "country", "path": ["issuing_country"] },
        { "id": "picture", "path": ["picture"] },
        { "id": "given_name", "path": ["given_name"] },
        { "id": "family_name", "path": ["family_name"] },
        { "id": "assistance", "path": ["assistance"], "values": ["A"] }
      ],
      "claim_sets": [
        ["expiry", "country", "picture", "assistance"],
        ["expiry", "country", "picture"],
        ["expiry", "country", "given_name", "family_name", "assistance"],
        ["expiry", "country", "given_name", "family_name"]
      ]
    }
  ]
}
```

## Attestation rulebook

The draft [Attestation Rulebook](rulebooks/european-disability-card/0.3/rulebook-european-disability-card.md) specifies the European Disability Card as an attestation type for EUDI Wallets, following the Attestation Rulebook template of the catalogue of attestations, which extends the [EU rulebook template](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/tree/main/template). It sets the rules the type metadata can't express: the governing framework, no personal data beyond Annex I, which claims must be selectively disclosable, holder binding, trust through OpenID Federation, admission of card issuers, the transition to X.509 and a qualified electronic seal, validity, revocation with deadlines, and what verifiers may check, ask for and keep. Its Annex A lists the open issues. [`schema-meta.json`](rulebooks/european-disability-card/0.3/schema-meta.json) is the matching machine-readable record for a catalogue of attestations ([EC TS11](https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications/blob/main/docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md), section 4.3).

| Rulebook | Trust |
| --- | --- |
| [0.3](rulebooks/european-disability-card/0.3/rulebook-european-disability-card.md) | As 0.2, on the catalogue's rulebook template: the Findynet Network's rules as an interim governing framework until the Directive applies, revocation within 24 hours, and type metadata 0.2.0, in which `picture` is present only if the card has one. The current draft. |
| [0.2](rulebooks/european-disability-card/0.2/rulebook-european-disability-card.md) | Non-qualified EAA. OpenID Federation with Findynet Cooperative's trust anchor as the interim list of card issuers, with a transition to X.509, a QSealC and the Commission's list. Type metadata 0.1.0. |
| [0.1](rulebooks/european-disability-card/0.1/rulebook-european-disability-card.md) | QEAA or PuB-EAA, signed with `x5c` and validated against the EU trusted lists. |

## Regenerating

`scripts/generate_type.py` writes the type metadata and the 24 card templates from [`scripts/translations.json`](scripts/translations.json), and updates `vct#integrity` in the examples. `scripts/generate_examples.py` then signs each `*-claims.json` in `examples/sd-jwt-vc/` with a new ES256 key and certificate, and rewrites the other example files, including the federation's trust chain for the issuer. It needs `pip install cryptography`.

```sh
python3 scripts/generate_type.py
python3 scripts/generate_examples.py
python3 scripts/check_integrity.py
```

Run `generate_type.py` only for a version that isn't released yet. To change a released version, raise `VERSION` (and `TEMPLATE`, if the templates change) in the script first.

## Versions

Versions follow [Semantic Versioning](https://semver.org/). 0.x versions are drafts. A change that existing credentials or wallets can't handle raises the major version, a new optional claim or label the minor version, and a fix to a text the patch version.

A published version doesn't change. Changes are published as a new version under a new URL, and CI checks that each released version (git tag `v0.1.0`, …) is unchanged and that every `#integrity` value matches its file.

| Version | `vct` | Changes |
| --- | --- | --- |
| 0.2.0 | `https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json` | `picture` is no longer mandatory: until the Directive applies, a card may have no picture. |
| 0.1.0 | `https://disability.digicredential.eu/credentials/0.1.0/EuropeanDisabilityCardVCT.json` | First draft. |
