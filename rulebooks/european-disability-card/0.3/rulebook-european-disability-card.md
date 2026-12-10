# Attestation Rulebook for attestations of type European Disability Card

| Version | Date | Status | Changes |
| --- | --- | --- | --- |
| 0.3 | 2026-12-10 | Draft, not accepted | Rewritten on the Attestation Rulebook template of the catalogue of attestations: governing framework (section 1.2), eligibility and identification (4.1, 4.2), several attestations (4.4), checks by a Relying Party (4.5), validity and revocation events with deadlines and status numbers (chapter 6), versions and changes (7.3), deviations (7.4). Specifies type metadata 0.2.0, in which `picture` is conditional: until the Directive applies, a card may have no picture. The trust anchor and the transition to X.509 certificates don't change. |
| 0.2 | 2026-12-04 | Superseded by version 0.3 | Issued as a non-qualified EAA, so that card issuers that are neither QTSPs nor public sector bodies can issue it now. Trust through an OpenID Federation whose members are the authorised card issuers, admitted by Findynet Cooperative on their government's authorisation, until the Commission's list of card issuers replaces it. |
| 0.1 | 2026-12-03 | Superseded by version 0.2 | First draft. |

**Schema Provider:** Findynet Cooperative

**Governing framework:** the rules of the Findynet Network, as an interim framework, until [Directive (EU) 2024/2841][Directive] and its [Delegated Regulation] apply ([section 1.2](#12-governing-framework))

**Contact and feedback:** [github.com/FindyFi/disability-vct/issues](https://github.com/FindyFi/disability-vct/issues)

**Security contact:** members of the Findynet Network report through the Network's incident reporting. Anyone else reports to Findynet Cooperative at [support@findy.fi](mailto:support@findy.fi), not in a public issue.

**Machine-readable schema:** [`schema-meta.json`](schema-meta.json) (the `SchemaMeta` record of [EC TS11], section 4.3)

> **Status.** This Rulebook is a draft by the Schema Provider. It is not the digital version of the European Disability Card that the European Commission will set by implementing acts under Article 9 of [Directive (EU) 2024/2841][Directive], and it doesn't prejudge them. It shows how the card can be issued to a EUDI Wallet today, by the bodies that issue the card today, with the data set that the Directive and the [Delegated Regulation] already fix, and it is meant as input to that work.

## 1 Introduction

### 1.1 Document scope and purpose

This Rulebook specifies the attestation type *European Disability Card*: the digital version of the European Disability Card of [Directive (EU) 2024/2841][Directive] (the Directive), issued to a EUDI Wallet as an IETF SD-JWT VC.

An attestation of this type shows that its subject, a natural person, holds a valid European Disability Card: proof of a disability status, or of an entitlement to specific services based on a disability, recognised by the competent authorities of the holder's Member State of residence (Article 1(a) and Article 4(a) of the Directive). It carries the data printed on the card and nothing more. It doesn't say what the disability is, how severe it is, or on what decision the card is based.

Cards issued by one Member State are recognised in all Member States (Article 7(2)). A holder visiting another Member State gets the special conditions or preferential treatment, such as reduced fares or free entry, that the host Member State offers to its own persons with disabilities (Article 5). Which conditions a card entitles the holder to is the Relying Party's decision, under the law and practice of the Member State where it offers them. The attestation proves that the card is valid; it grants nothing by itself.

The card is not an identity document. Until the Directive applies, a card may have no picture of the holder ([section 2.4](#24-conditional-attributes)).

An attestation of this type is a non-qualified electronic attestation of attributes (EAA), so that card issuers that are neither qualified trust service providers nor public sector bodies can issue it ([section 7.1](#71-legal-category-and-applicable-law)).

The Directive requires the card to be issued as a physical card following the format of its Annex I, and to be complemented by an accessible digital version once the Commission has laid down the technical specifications (Article 7(5)). Persons with disabilities can ask for the physical card, the digital version or both. The Directive's timeline, counted from its entry into force:

| When | What | Directive |
| --- | --- | --- |
| 30 months | Member States adopt and publish their transposition measures. | Article 21(1) |
| 42 months | Member States apply those measures, and the physical card carries the QR code of the Delegated Regulation. | Article 21(1), Article 7(1) |
| not fixed | The Commission sets the digital version and its common technical specifications by implementing acts, including its use in a digital identity wallet at Union level. | Article 9 |

In this Rulebook, "when the Directive applies" means when the issuing Member State applies its measures transposing the Directive.

The Commission adopted the [Delegated Regulation] on the QR code of the physical card on 1 July 2026 (C(2026) 4534). This Rulebook uses the same data set for the digital version, so that a card and its digital version say the same thing.

The [SD-JWT VC Type Metadata][VCT] published at the `vct` URL in [section 3.2](#32-sd-jwt-vc-based-encoding) carries the display information: the card's name and description in the 24 official languages of the Union, labels for each claim, and a card template per language that draws the front side of the card of Annex I. This Rulebook adds the rules the type metadata can't express: which claims may be disclosed selectively, who may receive and issue the attestation, holder binding, trust, validity and revocation, and what Relying Parties may ask for and keep.

The European Parking Card for persons with disabilities (Article 8 and Annex II of the Directive) is out of scope.

### 1.2 Governing framework

Until the Directive applies, the rules of the Findynet Network are the interim governing framework of this type. A card issuer becomes a member of the Findynet Network when Findynet Cooperative admits it to the trust anchor of [chapter 5](#5-trust-anchors), and is bound by the Network's rules as a member.

Once the Directive applies, the Directive, the measures transposing it and the [Delegated Regulation] become the governing framework, and they bind card issuers by law. A later version of this Rulebook will then point the rows below to them ([Annex A](#annex-a-open-issues)). Where the law and the Network's rules differ, the law prevails; [section 7.4](#74-deviations) records where this Rulebook chooses between them.

Relying Parties are not bound by the Network's rules. For them, the Relying Party requirements of this Rulebook describe what a correct verification is, not a contractual obligation, except where they restate law.

| Topic | Where the rule is |
| --- | --- |
| Who may become an issuer of this type, and how one is removed | [Section 5.2](#52-who-may-issue): only card issuers designated by a Member State, admitted on their government's authorisation. Membership of the Findynet Network follows from admission. |
| Identification of the subject at issuance | The Findynet Network's rules (electronic identification at assurance level substantial or high, Article 8 of the [European Digital Identity Regulation]). [Section 4.2](#42-identification-of-the-subject) adds how the subject is matched with the card. The card itself is applied for under the Member State's procedures. |
| Revocation after a mis-issuance or a compromise of a signing key | The Findynet Network's rules. [Section 6.3](#63-when-an-attestation-is-revoked) sets the deadlines. |
| Reporting security incidents | The Findynet Network's rules. Others: the Security contact above. |
| Issuance and presentation protocols, interoperability profile | [Section 3.2](#32-sd-jwt-vc-based-encoding) and [chapter 5](#5-trust-anchors). Later, the Commission's implementing acts under Article 9 of the Directive. |
| Trust infrastructure, registration and key rotation | [Chapter 5](#5-trust-anchors): a trust anchor of its own, operated by Findynet Cooperative under the Network's rules, until the Commission's list of card issuers replaces it ([section 5.6](#56-transition-to-x509-certificates)). |
| Complaints and disputes between participants | Between members of the Findynet Network, the Network's dispute resolution. Decisions on the card itself follow the issuing Member State's procedures. |
| Changes to this Rulebook | [Section 7.3](#73-versions-and-changes) |

### 1.3 Key words

This document uses the capitalised key words 'SHALL', 'SHOULD' and 'MAY' as specified in RFC 2119, i.e., to indicate requirements, recommendations and options specified in this document. In addition, 'must' (non-capitalised) is used to indicate an external constraint, i.e., a requirement that is not mandated by this document, but, for instance, by an external document. The word 'can' indicates a capability, whereas other words, such as 'will', and 'is' or 'are' are intended as statements of fact.

### 1.4 Terminology

This document uses the terminology of the [ARF] and the definitions of Article 3 of the Directive. In addition:

- **Card:** the physical version of the European Disability Card, in the format of Annex I to the Directive.
- **Digital version:** an attestation of the type this Rulebook specifies.
- **Card issuer:** the competent authority or body that a Member State designates to issue, renew and withdraw the card (Article 12(1) of the Directive). It is the controller of the personal data (Article 7(3)).
- **Card record:** the card issuer's record of a card it has issued: the data printed on the card and whether the card is valid.
- **Letter 'A':** the optional marking of Annex I, point 8, that the card entitles the holder to be accompanied by one or more personal assistants or other accompanying or assisting persons, or by assistance animals, or that the holder has an increased need for support, in accordance with national law or practice.
- **QR payload:** the data that the QR code on the card carries under Annex I to the [Delegated Regulation].
- **Findynet Network:** the trust network whose rules bind its members, operated by Findynet Cooperative.
- **Federation:** the [OpenID Federation] of [chapter 5](#5-trust-anchors), whose trust anchor's subordinates are the authorised card issuers.
- **Commission's list of card issuers:** the information on card issuers that Member States notify to the Commission and that the Commission makes public ([Delegated Regulation], Article 6(2) and Annex III).

## 2 Attestation attributes and metadata

### 2.1 Introduction

The digital version "shall not contain more personal data than those provided for the physical version as set out in Annex I" (Article 7(5) of the Directive). The attributes are therefore exactly the data fields of Annex I:

| Annex I to the Directive | Attribute | QR payload (namespace `eu.edc`) |
| --- | --- | --- |
| Point 2: the forename of the card holder | `given_name` | `givenName` |
| Point 2: the surname of the card holder | `family_name` | `familyName` |
| Point 2: the date of birth of the card holder | `birthdate` | not included |
| Point 2: a picture of the card holder | `picture` | not included |
| Point 2: the serial or file number of the card | `document_number` | `sub` |
| Point 4: the date of issuance | `date_of_issuance` | not included |
| Point 4: the date of expiry | `date_of_expiry` | `exp` |
| Point 5: a country code surrounded by the circle of 12 stars | `issuing_country` | not included |
| Point 8: the optional letter 'A' | `assistance` | not included |
| Reverse side: information decided by the issuing Member State | `issuing_authority` | not included |

`issuing_authority` names the card issuer. It isn't personal data, and the reverse side of the card is where a Member State would print it.

The values SHALL be those of the card record, so that the attestation says what the card says. An attestation SHALL NOT contain an attribute that the card doesn't carry.

An attestation of this type SHALL NOT contain any other personal data. In particular, it SHALL NOT contain the type, nature, cause or degree of the holder's disability, a diagnosis or other health data, the content of the national disability certificate, card or decision on which the card is based, which of the grounds of Annex I, point 8, the letter 'A' is based on, or a national identification number. Issuers SHALL NOT add claims for such data, under any name.

Holding a European Disability Card is itself information about the holder's health. A presentation of any attestation of this type tells the Relying Party that the holder has a recognised disability status, even if it discloses no other claim. Issuers, Wallet Providers and Relying Parties process it as data concerning health ([GDPR], Article 9).

The attribute names are those the [PID Rulebook] uses in its SD-JWT VC encoding for the same data, so that a Relying Party can compare them with a PID. `assistance` is specific to this type.

Dates are full dates (`YYYY-MM-DD`, [RFC 3339]) as printed on the card, without a time zone. Text SHALL be UTF-8 in Unicode Normalization Form C, without transliteration, as the [Delegated Regulation] requires for the QR payload. Values are in the language and script of the card; there are no language variants. No attribute is derived.

Regarding ARB_12 of [Topic 12]: an attestation of this type is a non-qualified EAA, so it SHALL NOT carry the `category` claim. [ETSI TS 119 472-1] reserves that claim for QEAA and PuB-EAA (requirement EAA-5.2.2.1-01).

### 2.2 Mandatory attributes

| Data Identifier | Definition | Data type | Source | Example value |
| --- | --- | --- | --- | --- |
| `given_name` | The holder's forename(s), as printed on the card. | string | Card record | `Alexandra Maria` |
| `family_name` | The holder's surname(s), as printed on the card. | string | Card record | `Example` |
| `birthdate` | The holder's date of birth. | full-date | Card record | `1985-04-23` |
| `document_number` | The serial or file number of the card, at most 24 characters. It SHOULD be the number printed on the holder's card, if they have one. | string | Card record | `EDC0042117` |
| `date_of_issuance` | The date the card was issued or last renewed. | full-date | Card record | `2026-11-16` |
| `date_of_expiry` | The last day the card is valid (Article 7(6) of the Directive). | full-date | Card record | `2031-11-15` |
| `issuing_country` | The Member State that issued the card. | ISO 3166-1 alpha-2 code | The card issuer's designation ([section 5.5](#55-subordinate-statements)) | `FI` |

### 2.3 Optional attributes

| Data Identifier | Definition | Data type | Source | Example value |
| --- | --- | --- | --- | --- |
| `issuing_authority` | The name of the card issuer. An issuer MAY include it. | string | The card issuer | `Example Disability Card Authority` |

### 2.4 Conditional attributes

| Data Identifier | Definition | Data type | Presence condition | Example value |
| --- | --- | --- | --- | --- |
| `picture` | The picture of the holder, the same as on the card. | data URL ([RFC 2397]) of a JPEG image | Present if and only if the card carries a picture of the holder. | `data:image/jpeg;base64,/9j/4AAQ…` |
| `assistance` | The letter 'A' (Annex I, point 8). | string, the only value is `A` | Present, with the value `A`, if and only if the card carries the letter 'A'. | `A` |

Annex I, point 2, requires a picture on every card. Until the Directive applies, cards are issued under national practice, and some have no picture. The digital version of such a card has no `picture`, because it can't carry data the card doesn't ([section 2.1](#21-introduction)). Once the Directive applies in the issuing Member State, every card issued there has a picture, and so does its digital version.

`assistance` says only that the card carries the letter 'A'. What it entitles the holder to, for example free entry for a personal assistant, follows from the law and practice of the Member State where the holder uses the card (Article 5(2) of the Directive).

### 2.5 Mandatory metadata

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `vct` | The attestation type, see [section 3.2](#32-sd-jwt-vc-based-encoding). | URI | `https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json` |
| `iss` | The card issuer: the URI of the service that issues the attestation, not a website. It SHALL be the card issuer's Entity Identifier in the federation of [chapter 5](#5-trust-anchors). | URI | `https://edc.example.org` |
| `exp` | End of validity of the attestation ([section 6.1](#61-validity-period)). | number (seconds since the epoch) | `1952553599` |
| `status` | Status information for revocation ([section 6.2](#62-revocation-model)). | object | `{"status_list": {"idx": 2087, "uri": "https://edc.example.org/status/1"}}` |
| `cnf` | The public key of the Wallet Unit the attestation is bound to ([section 4.3](#43-holder-binding)). | JWK | `{"jwk": {"kty": "EC", "crv": "P-256", …}}` |

### 2.6 Optional metadata

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `vct#integrity` | Integrity hash of the type metadata ([W3C SRI]). It SHOULD be present. | string | `sha256-3Yn+naH5UnpOAYrEeVCgxF85dskq//H7CwwHmH+7UuI=` |
| `iat` | When the attestation was issued. | number | `1794819600` |
| `nbf` | Start of validity of the attestation. | number | `1794819600` |
| `fed` | The card issuer's Entity Identifier in the federation. If present, it SHALL equal `iss`. | URI | `https://edc.example.org` |

An attestation of this type SHALL NOT carry `jti` or any other identifier that the holder can't withhold, because Relying Parties could use it to link the holder's presentations. `document_number` identifies the card, and the holder can withhold it.

### 2.7 Conditional metadata

None. Every metadata claim is either always present or present at the issuer's choice.

## 3 Attestation encoding

### 3.1 ISO/IEC 18013-5-compliant encoding

This version of the Rulebook doesn't define an ISO/IEC 18013-5 (mdoc) encoding.

The QR payload of the [Delegated Regulation] follows the mdoc data model, with document type `eu.edc` and namespace `eu.edc`, for a static payload printed on the card. The column *QR payload* of [section 2.1](#21-introduction) maps its elements to the attributes of this Rulebook. An mdoc encoding of the digital version is expected from the implementing acts under Article 9 of the Directive, and a later version of this Rulebook will follow it.

### 3.2 SD-JWT VC-based encoding

An attestation of this type SHALL be an SD-JWT VC as specified in [SD-JWT VC], with the JWT header `typ` `dc+sd-jwt`, signed with ES256. It is issued over [OpenID4VCI] and presented over [OpenID4VP].

This version of the Rulebook doesn't require the SD-JWT VC profile of [HAIP] (ARB_01b). HAIP requires every SD-JWT VC to carry the issuer's signing certificate and its chain in the `x5c` header (section 6.1.1), and this version resolves the issuer's key through the federation instead ([chapter 5](#5-trust-anchors)). Otherwise the attestation follows HAIP: ES256, holder binding with a `jwk` in `cnf` and a Key Binding JWT at every presentation, and a `status_list` with a unique, unpredictable index for each attestation. Adding `x5c` ([section 5.6](#56-transition-to-x509-certificates)) makes it HAIP-compliant without other changes.

The Verifiable Credential Type is:

```text
https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json
```

The URL is unique by construction (ARB_05), and the [Type Metadata][VCT] it resolves to doesn't change: changes are published as a new version under a new URL ([section 7.3](#73-versions-and-changes)). Its SHA-256 integrity value is `sha256-3Yn+naH5UnpOAYrEeVCgxF85dskq//H7CwwHmH+7UuI=`. Issuers SHOULD pin it with `vct#integrity`.

The earlier version `https://disability.digicredential.eu/credentials/0.1.0/EuropeanDisabilityCardVCT.json` is superseded. It differs only in marking `picture` as mandatory; Rulebook versions 0.1 and 0.2 specify it.

Each attribute of chapter 2 is encoded as a top-level claim of the same name. Dates are strings in the RFC 3339 `full-date` format `YYYY-MM-DD`.

#### Selective disclosure

Following ARB_30:

- The claims that identify the holder or the card, `given_name`, `family_name`, `birthdate`, `picture` and `document_number`, SHALL be selectively disclosable. A holder can then prove a valid card without revealing who they are, and show the picture to prove that the card is theirs without revealing their name.
- `assistance` and `issuing_authority` SHALL be selectively disclosable. `issuing_authority` can reveal where the holder lives, for example when cards are issued regionally.
- `date_of_issuance`, `date_of_expiry` and `issuing_country` SHALL NOT be selectively disclosable. A Relying Party always learns when the card expires and which Member State issued it.
- The metadata of sections 2.5 and 2.6 SHALL NOT be selectively disclosable, as [SD-JWT VC] requires for `iss`, `nbf`, `exp`, `cnf`, `vct`, `vct#integrity` and `status`. The same applies to `iat` and `fed`.

The type metadata records these rules as `"sd": "allowed"` and `"sd": "never"`.

#### Claims

| Data Identifier | Claim name | Encoding | Reference | Disclosable |
| --- | --- | --- | --- | --- |
| `given_name` | `given_name` | string | [OIDC], section 5.1 | MUST |
| `family_name` | `family_name` | string | [OIDC], section 5.1 | MUST |
| `birthdate` | `birthdate` | string, `YYYY-MM-DD` | [OIDC], section 5.1 | MUST |
| `picture` | `picture` | string | [OIDC], section 5.1. A data URL, as in the [PID Rulebook], not a link to a picture. | MUST |
| `document_number` | `document_number` | string | Private name (ARB_06b), as in the [PID Rulebook] | MUST |
| `date_of_issuance` | `date_of_issuance` | string, `YYYY-MM-DD` | Private name (ARB_06b), as in the [PID Rulebook] | MUST NOT |
| `date_of_expiry` | `date_of_expiry` | string, `YYYY-MM-DD` | Private name (ARB_06b), as in the [PID Rulebook] | MUST NOT |
| `issuing_country` | `issuing_country` | string, ISO 3166-1 alpha-2 | Private name (ARB_06b), as in the [PID Rulebook] | MUST NOT |
| `issuing_authority` | `issuing_authority` | string | Private name (ARB_06b), as in the [PID Rulebook] | MUST |
| `assistance` | `assistance` | string, only the value `A` | Private name (ARB_06b), specific to this type | MUST |
| `vct` | `vct` | string | [SD-JWT VC] | MUST NOT |
| `vct#integrity` | `vct#integrity` | string | [SD-JWT VC] | MUST NOT |
| `iss` | `iss` | string | [RFC 7519], section 4.1.1 | MUST NOT |
| `iat` | `iat` | number | [RFC 7519], section 4.1.6 | MUST NOT |
| `nbf` | `nbf` | number | [RFC 7519], section 4.1.5 | MUST NOT |
| `exp` | `exp` | number | [RFC 7519], section 4.1.4 | MUST NOT |
| `cnf` | `cnf` | object | [RFC 7800] | MUST NOT |
| `fed` | `fed` | string | Private name (ARB_06b). The issuer's OpenID Federation Entity Identifier, as [DIIP] uses it. | MUST NOT |
| `status` | `status` | object | [Token Status List] | MUST NOT |

Issuers SHALL NOT add claims about the subject other than those of chapter 2 ([section 2.1](#21-introduction)). Relying Parties SHALL ignore claims they don't understand.

#### Card template

The type metadata gives a card template for each of the 24 official languages of the Union. Each draws the front side of the card as Annex I to the Directive shows it, at ID-1 size: dark blue (RGB 0, 68, 148) and light blue (RGB 0, 110, 183), the country code in the circle of 12 stars, 'European Disability Card' in English and in the template's language in Arial or another sans-serif font, the same words in braille with the Marburg code dimensions, the letter 'A', a picture area and the six data fields, each labelled in the template's language and in English.

A template can't show the picture, because SD-JWT VC allows placeholders only in text. The picture area shows a silhouette, and wallets show the `picture` claim, if present, beside the card. The letter 'A' is shown when `assistance` is disclosed. Each template has a title and a description, filled with the claims, for screen readers.

Wallets show the template in the user's language. Annex I, point 10, asks the physical card to show its entries in English and in an official language of the issuing Member State. A template can't depend on a claim, so the second language of the digital card is the user's.

#### Example

The repository's [example claims](../../../examples/sd-jwt-vc/european-disability-card-claims.json) and [SD-JWT VC](../../../examples/sd-jwt-vc/european-disability-card.sd-jwt) show an issued attestation from an example issuer. The claims before signing, with the picture shortened and the claims the issuer adds when signing:

```json
{
  "vct": "https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json",
  "vct#integrity": "sha256-3Yn+naH5UnpOAYrEeVCgxF85dskq//H7CwwHmH+7UuI=",
  "iss": "https://edc.example.org",
  "iat": 1794819600,
  "exp": 1952553599,
  "status": { "status_list": { "idx": 2087, "uri": "https://edc.example.org/status/1" } },
  "cnf": { "jwk": { "kty": "EC", "crv": "P-256", "x": "…", "y": "…" } },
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

### 3.3 W3C Verifiable Credentials Data Model-based encoding

This version of the Rulebook doesn't define a W3C VCDM encoding.

## 4 Attestation issuance and usage

### 4.1 Eligibility

An attestation of this type is issued only to a natural person who holds a valid card, issued by the card issuer that issues the attestation. Eligibility follows from the card alone: the Member State's competent authorities decide on the disability status and the card issuer issues the card under the Member State's procedures. Issuing the digital version involves no further judgement. The attestation is never issued without a card.

### 4.2 Identification of the subject

A card may be applied for on paper, without electronic identification, under the Member State's procedures. An application made electronically SHALL identify the applicant with electronic identification at assurance level substantial or high.

The digital version is always issued electronically. The issuer identifies and authenticates the person receiving it as the governing framework requires ([section 1.2](#12-governing-framework)): with electronic identification at assurance level substantial or high. In addition:

- The issuer SHALL match the identified person to a card record, using the identifiers that record holds, for example a national identification number, or the name and date of birth. If the match isn't unique, the issuer SHALL NOT issue the attestation.
- The issuer SHALL issue the attestation only to the holder of the card. This version doesn't define issuing to a person authorised to act for the holder ([Annex A](#annex-a-open-issues)).

### 4.3 Holder binding

The catalogue record says `bindingType` `key`.

- The attestation SHALL be bound to a key of the Wallet Unit with a `cnf` claim. The key SHALL be one whose possession the Wallet Unit proved during issuance ([OpenID4VCI] proof of possession).
- A Relying Party SHALL require a Key Binding JWT and SHALL reject a presentation without one.

Binding keeps the attestation from being copied to another wallet; the holder gets it again in a new wallet by asking the card issuer ([section 4.4](#44-several-attestations-and-re-issuance)). The attestation isn't meant to be presented by anyone but the holder; see [section 4.5](#45-verification-by-a-relying-party) for assisted use.

Key binding shows that the attestation is presented from the Wallet Unit it was issued to, not that the person presenting it is the holder. That is checked as on the physical card ([section 4.5](#45-verification-by-a-relying-party)). The attestation is not cryptographically bound to another attestation, such as a PID.

The catalogue record's `attestationLoS` `iso_18045_high` reflects that the holder's key is held by a Wallet Unit; it is a proposal ([Annex A](#annex-a-open-issues)).

### 4.4 Several attestations and re-issuance

- A holder MAY hold several valid attestations of this type at once, for example in several wallets. An issuer MAY issue a batch of attestations at once that differ only in their key and status index, so that presentations can't be linked by the attestation.
- When the holder asks again, the issuer issues a new attestation from the card record on that day. It doesn't revoke the earlier ones, because they state the same facts.
- When the card is renewed, withdrawn or its data changes, the issuer SHALL revoke every valid attestation of the card ([section 6.3](#63-when-an-attestation-is-revoked)), and issues new ones for a renewed card at the holder's request.
- A holder who loses a device obtains a new attestation as above, and SHOULD ask for the attestations on the lost device to be revoked ([section 6.4](#64-revocation-at-the-holders-request)).

### 4.5 Verification by a Relying Party

In addition to verifying the presentation and the issuer ([section 5.3](#53-verifying-the-issuer)), a Relying Party:

- SHALL check that `vct` is the URL of [section 3.2](#32-sd-jwt-vc-based-encoding);
- SHALL require a Key Binding JWT ([section 4.3](#43-holder-binding));
- SHALL reject an attestation whose `exp` or `date_of_expiry` has passed;
- SHALL check the attestation's status ([section 6.5](#65-status-publication)).

A valid attestation lets the Relying Party conclude that a card issuer of the Member State `issuing_country` has issued a card to the holder, valid until `date_of_expiry`, and that it hasn't been withdrawn since the status list was published. It doesn't tell which special conditions the holder is entitled to; that follows from the Relying Party's own terms and the law of its Member State (Article 5 of the Directive).

A card is used in person: the holder shows it at a ticket office, an entrance or to a conductor, and the person checking it compares the picture with the person in front of them. The digital version is checked the same way:

- A Relying Party that needs to know that the attestation belongs to the person presenting it SHOULD request `picture` and compare it with that person.
- If the card has no picture ([section 2.4](#24-conditional-attributes)), the Relying Party MAY instead request `given_name` and `family_name`, and compare them with a PID presented in the same transaction or with an identity document. The card is not an identity document, so a Relying Party that needs to identify the holder uses a PID or an identity document for that.

A presentation without `assistance` doesn't show that the card has no letter 'A': the holder may have withheld it.

Some holders need someone else to operate their wallet, and a card can be applied for by an authorised person on the holder's behalf (Article 7(4) of the Directive). This version of the Rulebook doesn't define how a representative presents the holder's attestation ([Annex A](#annex-a-open-issues)).

A Relying Party SHALL reject an attestation whose issuer it can't verify ([section 5.3](#53-verifying-the-issuer)). When the status can't be fetched, [section 6.5](#65-status-publication) applies.

### 4.6 Data minimisation

Many services need no more than this: a valid card from any Member State, that it is the presenter's, and for some, whether the letter 'A' is on it.

- Such a Relying Party SHOULD request only `date_of_expiry`, `issuing_country`, `picture` and, where its special conditions extend to accompanying persons or assistance animals, `assistance`. The [example DCQL query](../../../examples/dcql-query.json) asks for these, or for the name instead of the picture if the card has none.
- A Relying Party SHOULD NOT request `given_name`, `family_name`, `birthdate` or `document_number` unless it needs them, for example `birthdate` for conditions that also depend on age.

The personal data of the digital version must be readable only by authorised users (Article 7(5) of the Directive). A Relying Party SHALL be registered under the [European Digital Identity Regulation], with a registration that lists the attributes of this type it intends to request. Wallet Units SHALL show the user which Relying Party asks for the attestation and which claims before presenting it.

The attestation is meant for any Relying Party that offers special conditions or preferential treatment to persons with disabilities: public authorities and private operators of services, passenger transport, and other activities and facilities (Article 2(1) of the Directive). Beyond registration, this Rulebook places no restriction on which Relying Parties may request it.

Following the rules the [Delegated Regulation] sets for reading the QR code (Article 7(2) and (3)):

- A Relying Party SHALL NOT retain the presented claims after it has verified them and given the holder the special conditions, unless Union or national law requires it.
- Verifying a presentation SHALL NOT notify the card issuer. Status lists ([section 6.5](#65-status-publication)) are fetched without identifying the attestation being checked.

## 5 Trust anchors

### 5.1 Trust model

Trust in issuers of this attestation type is established with [OpenID Federation]. The trust anchor is `https://disability-card-issuers.trustregistry.eu`, operated by Findynet Cooperative.

- The trust anchor's immediate subordinates are card issuers, and only card issuers. The federation has no intermediate entities.
- Being a subordinate of the trust anchor means: the Member State recorded in the Subordinate Statement ([section 5.5](#55-subordinate-statements)) has designated the entity as a card issuer, and the entity is authorised to issue attestations of this type for that Member State. It doesn't authorise the entity to issue anything else.
- The trust anchor's Entity Configuration SHALL include `federation_entity` metadata with `organization_name` `Findynet Cooperative`, a `federation_fetch_endpoint`, a `federation_list_endpoint`, and a `policy_uri` that leads to the admission policy of [section 5.2](#52-who-may-issue). The list endpoint lists all card issuers, so anyone can read the current list of authorised card issuers.
- An issuer's Entity Identifier is the `iss` of the attestations it issues, and its signing keys are in the `openid_credential_issuer` metadata of its Entity Configuration ([section 5.4](#54-the-card-issuers-entity-configuration)).

In the catalogue of attestations, this trust model is recorded as a `TrustAuthority` with `frameworkType` `openid_federation` and the trust anchor's Entity Identifier as `value` ([EC TS11], section 4.3.3).

The federation is an interim list of authorised card issuers, until the Commission's list of card issuers replaces it ([section 5.6](#56-transition-to-x509-certificates)).

### 5.2 Who may issue

The issuer of an attestation of this type SHALL be a card issuer of the holder's Member State of residence, or a body acting on its behalf. The card issuer remains the controller of the personal data (Article 7(3) of the Directive).

Card issuers are the competent authorities or bodies that Member States designate (Article 12(1) of the Directive). Some are neither qualified trust service providers nor public sector bodies; in some Member States a foundation issues the card.

- A card issuer applies to Findynet Cooperative to become a subordinate of the trust anchor. On admission it becomes a member of the Findynet Network ([section 1.2](#12-governing-framework)).
- The applicant SHALL provide its government's authorisation: a statement or decision by the competent authority of the Member State that the applicant is designated as the authority or body that issues the European Disability Card in that Member State (Article 12(1) of the Directive). The applicant SHALL deliver it in a manner that lets Findynet Cooperative establish that it comes from that authority, for example signed with the authority's qualified electronic signature or seal, or confirmed by the Member State's national contact point (Article 12(2)).
- Findynet Cooperative SHALL verify the authorisation with the means necessary before it adds the applicant, for example by validating the signature or seal, checking official publications, or confirming with the authority through contact details it has obtained independently. It SHALL also verify the applicant's legal identity and organisation identifier, and that the applicant controls its Entity Identifier and federation keys.
- Findynet Cooperative SHALL publish its admission policy at the trust anchor's `policy_uri`.
- A Member State can have more than one card issuer, for example regional ones. Each is admitted separately.
- A card issuer SHALL tell Findynet Cooperative without delay when its designation ends or changes. Findynet Cooperative SHALL stop issuing Subordinate Statements about an entity within 24 hours of learning that its designation has ended, and SHALL review each membership at least once a year.

A Relying Party can tell from the trust chain that an issuer may issue this type, because the trust anchor admits only card issuers, and it can tell for which Member State from the metadata policy ([section 5.5](#55-subordinate-statements)).

Once its Subordinate Statements have expired, Relying Parties can no longer resolve a trust chain for the former card issuer, and its attestations, including those already issued, fail verification ([section 6.3](#63-when-an-attestation-is-revoked)). The Member State's new card issuer issues new attestations to the holders.

### 5.3 Verifying the issuer

A Relying Party SHALL configure `https://disability-card-issuers.trustregistry.eu` as the trust anchor for this attestation type, and SHALL accept no other. To verify the issuer of an attestation, it SHALL:

1. Resolve a trust chain from the attestation's `iss` to the trust anchor: the card issuer's Entity Configuration, the trust anchor's Subordinate Statement about it, and the trust anchor's Entity Configuration. The chain SHALL be valid and unexpired, and the card issuer SHALL be an immediate subordinate of the trust anchor.
2. Apply the metadata policy to the card issuer's metadata.
3. Verify the attestation's signature with the key in the resolved `openid_credential_issuer` `jwks` that the attestation's `kid` names.
4. Check that the resolved `edc_issuing_country` is the attestation's `issuing_country`.

It SHALL reject the attestation if any step fails. A Wallet Unit SHOULD carry out steps 1 to 3 before it accepts an attestation of this type, and SHOULD show the user the resolved `organization_name`.

### 5.4 The card issuer's Entity Configuration

A card issuer SHALL publish an Entity Configuration at `/.well-known/openid-federation` under its Entity Identifier. Its essential content:

| Claim | Content |
| --- | --- |
| `iss`, `sub` | The card issuer's Entity Identifier. It is the `iss` of the attestations it issues. |
| `jwks` | The card issuer's federation entity keys, which sign the Entity Configuration. |
| `authority_hints` | `["https://disability-card-issuers.trustregistry.eu"]` |
| `metadata.federation_entity` | `organization_name`, and `contacts` for questions about the card issuer's attestations. |
| `metadata.openid_credential_issuer` | The card issuer's Credential Issuer Metadata ([OpenID4VCI]), with a credential configuration whose `vct` is this type, and a `jwks` member with the keys that sign the attestations and the status lists, each with a `kid`. |
| `metadata.vc_issuer` | SHOULD be present, with the same `jwks`, where [DIIP] looks for them. |

The card issuer SHALL name the attestation's signing key with the `kid` header of the attestation. It SHOULD add the `fed` claim to its attestations. It MAY also publish `/.well-known/jwt-vc-issuer` metadata with the same keys, for wallets that don't support OpenID Federation; that metadata doesn't establish trust in the issuer.

### 5.5 Subordinate Statements

The trust anchor publishes a Subordinate Statement about each card issuer at its `federation_fetch_endpoint`. Its essential content:

| Claim | Content |
| --- | --- |
| `iss` | `https://disability-card-issuers.trustregistry.eu` |
| `sub` | The card issuer's Entity Identifier. |
| `iat`, `exp` | `exp` SHALL be no later than 24 hours after `iat`, so that a withdrawal takes effect within a day. |
| `jwks` | The card issuer's federation entity keys, as Findynet Cooperative verified them. |
| `constraints` | `{"max_path_length": 0}`: the card issuer has no subordinates of its own. |
| `metadata_policy` | Sets the metadata that Findynet Cooperative verified at admission, so that the card issuer can't assert it itself. See below. |

The metadata policy SHALL set these values with the `value` operator:

| Metadata | Parameter | Value |
| --- | --- | --- |
| `federation_entity` | `organization_name` | The card issuer's legal name. |
| `openid_credential_issuer` | `edc_issuing_country` | The ISO 3166-1 alpha-2 code of the Member State that designated the card issuer. |
| `openid_credential_issuer` | `edc_organization_identifier` | The card issuer's organisation identifier in the form that qualified certificates for legal persons use in the `organizationIdentifier` attribute ([ETSI EN 319 412-1], section 5.1.4), for example `NTRFI-1234567-8` for a Finnish business ID. |

`edc_issuing_country` and `edc_organization_identifier` are metadata parameters that this Rulebook defines for card issuers. The organisation identifier links the card issuer to its qualified electronic seal certificate and to the Commission's list of card issuers, which records each card issuer's registration number ([Delegated Regulation], Annex III).

For example, the metadata policy of a Finnish card issuer ([full example](../../../examples/federation/subordinate-statement.json)):

```json
{
  "federation_entity": {
    "organization_name": { "value": "Example Disability Card Authority" }
  },
  "openid_credential_issuer": {
    "edc_issuing_country": { "value": "FI" },
    "edc_organization_identifier": { "value": "NTRFI-1234567-8" }
  }
}
```

### 5.6 Transition to X.509 certificates

The federation is an interim list of authorised card issuers. The [Delegated Regulation] requires the QR code on the physical card to be sealed with a qualified electronic seal (Article 6(1)), and each Member State to notify the Commission of its card issuers, with their registration numbers and the certificates of their seals; the Commission makes that information public (Article 6(2) and Annex III). Every card issuer will then have a qualified electronic seal certificate (QSealC), and the Commission's list will name the authorised card issuers. A card issuer can get a QSealC from any qualified trust service provider in the Union. Its private key must be in a qualified seal creation device, such as a certified hardware security module or a qualified trust service provider's remote sealing service.

- **Already now:** a card issuer that has a QSealC MAY sign attestations with its key and add the certificate and its intermediate certificates, without the trust anchor, in the `x5c` header, keeping the `kid`. The key SHALL also be in its federation metadata, and the certificate's `organizationIdentifier` SHALL be the `edc_organization_identifier` of its Subordinate Statement. Such an attestation is verifiable both through the federation and with X.509, and it is HAIP-compliant ([section 3.2](#32-sd-jwt-vc-based-encoding)).
- **When the Commission's list is available:** a later version of this Rulebook will require `x5c` with a QSealC. A Relying Party will then validate the certificate chain to a trust anchor in the EU trusted lists, reached from the [EU List of Trusted Lists][LOTL], and check the certificate's `organizationIdentifier` against the registration numbers on the Commission's list. That list replaces the federation.
- **Retiring the trust anchor:** that later version will set a transition period. Findynet Cooperative will keep the trust anchor running until the attestations that rely on it have expired or been replaced.
- **Legal category:** a card issuer that is a public sector body, or acts on behalf of the public sector body responsible for the authentic source, can be notified as a provider of PuB-EAA (Article 45f of the [European Digital Identity Regulation]). Its attestations are then PuB-EAA, carry the `category` claim and follow [ETSI TS 119 472-1]; version 0.1 of this Rulebook describes that case. Other card issuers keep issuing a non-qualified EAA, with `x5c`.

The attestation type doesn't change: the `vct`, its type metadata and the claims stay the same. Holders only receive new attestations.

## 6 Validity and revocation

### 6.1 Validity period

An attestation is valid from `iat`, or from `nbf` if present, until `exp`.

`exp` SHALL NOT be later than the end of `date_of_expiry`. The card's validity can last many years (Article 7(6) of the Directive), and so can the attestation's; the status list ([section 6.2](#62-revocation-model)) covers changes in between. An issuer MAY issue attestations with a shorter validity, renewing them before they expire. With batches of attestations ([section 4.4](#44-several-attestations-and-re-issuance)), this also makes the holder's presentations harder to link.

Relying Parties SHALL NOT refuse a valid attestation only because of the age of its `iat`: its status shows whether the card is still valid.

### 6.2 Revocation model

A card can be withdrawn (Article 7(3) of the Directive), so every attestation of this type SHALL be revocable:

- The issuer SHALL include a `status` claim referring to an [IETF Token Status List][Token Status List]. Each attestation SHALL have its own unique, unpredictable index in the status list.
- The Status List Token SHALL be signed with a key the card issuer publishes in its federation metadata (the `status_list` metadata of [Token Status List], or the same `jwks` as the attestation).
- Suspension is not used. A revoked attestation stays revoked; the holder gets a new one if the card is valid again.

### 6.3 When an attestation is revoked

Each deadline counts from the moment the issuer records or learns of the event. 24 hours is the deadline the [Delegated Regulation] sets for updating the revocation lists of cards (Article 6(3)), so the card and its digital version change status together.

| Event | Action | Decided by | Takes effect within |
| --- | --- | --- | --- |
| The fact the attestation proves ends or changes | Revoke every attestation of the card when the card is withdrawn, renewed or its data changes; issue new ones for a renewed or corrected card on request ([section 4.4](#44-several-attestations-and-re-issuance)). | The card issuer, under the Member State's procedures | 24 hours |
| The attestation was issued with wrong data or to the wrong person | Revoke | The issuer | 24 hours |
| The issuer's signing key is compromised | Revoke every attestation signed with the key; the issuer MAY re-issue them with a new key. The issuer SHALL also notify Findynet Cooperative within 24 hours. | The issuer | 24 hours |
| The holder asks for revocation | Revoke the attestations the holder names | The issuer, on the holder's request | 24 hours |
| The holder's key or device is lost or compromised | Revoke, on the holder's request ([section 6.4](#64-revocation-at-the-holders-request)) | The issuer, on the holder's request | 24 hours |
| The issuer loses the right to issue this type | No revocation: its attestations fail verification once its trust chain ends ([section 5.2](#52-who-may-issue)). | Findynet Cooperative, on the end of the designation | 48 hours: 24 hours to stop issuing Subordinate Statements, and their lifetime of at most 24 hours ([section 5.5](#55-subordinate-statements)) |

### 6.4 Revocation at the holder's request

The holder MAY ask the issuer to revoke attestations issued to them, through the channel the issuer provides, authenticating as at issuance ([section 4.2](#42-identification-of-the-subject)) or in a way the card issuer accepts for requests about the card itself, so a lost device doesn't prevent the request. This version doesn't define requests made on the holder's behalf ([Annex A](#annex-a-open-issues)).

Deleting an attestation from a wallet doesn't revoke it.

### 6.5 Status publication

| Measure | Value |
| --- | --- |
| From a revocation decision to the published status | 24 hours |
| Maximum age of a status list an issuer publishes | 24 hours |
| Maximum age of a status list a Relying Party may rely on | 7 days |

A Relying Party SHALL check the status of the attestation. It MAY rely on a status list up to 7 days old, based on its own risk assessment and requirements, for example a conductor's device that is often offline. When it can't fetch the status and holds no list that recent, it decides on its own risk assessment whether to accept the attestation, for example by asking for the physical card instead.

## 7 Compliance and change

### 7.1 Legal category and applicable law

- **Legal category:** non-qualified electronic attestation of attributes under the [European Digital Identity Regulation]. Registration in the catalogue of attestations is optional for this category ([EC TS11], section 4.1). [Section 5.6](#56-transition-to-x509-certificates) describes the move to X.509 certificates and, where possible, to a PuB-EAA.
- **Applicable law:**
  - [Directive (EU) 2024/2841][Directive], once the issuing Member State applies it: the digital version carries no more personal data than the card (Article 7(5), [section 2.1](#21-introduction)), every card has a picture (Annex I, point 2, [section 2.4](#24-conditional-attributes)), and the digital version is accessible (Article 7(5)). The Commission's implementing acts under Article 9 will set the digital version; this Rulebook will follow them or be withdrawn.
  - The [Delegated Regulation]: this Rulebook applies its rules for the QR code to the digital version, for revocation (Article 6(3), [section 6.3](#63-when-an-attestation-is-revoked)) and for reading the data (Article 7(2) and (3), [section 4.6](#46-data-minimisation)).
  - The [GDPR]: an attestation of this type is data concerning health (Article 9, [section 2.1](#21-introduction)).
  - Accessibility: the type metadata gives the card's name and claim labels in the 24 official languages of the Union, and the card templates follow the colours and contrast of Annex I and have a text alternative. Wallets SHOULD present the attestation in accordance with the accessibility requirements for services of [Directive (EU) 2019/882][European Accessibility Act], for example as met by [EN 301 549].

### 7.2 Catalogue record

The `SchemaMeta` record in [`schema-meta.json`](schema-meta.json) follows the data model of [EC TS11], Annex A.2.

| `SchemaMeta` field | Value | Defined in |
| --- | --- | --- |
| `version` | `0.3.0` | The table of versions |
| `attestationLoS` | `iso_18045_high` | [Section 4.3](#43-holder-binding) (a proposal, [Annex A](#annex-a-open-issues)) |
| `bindingType` | `key` | [Section 4.3](#43-holder-binding) |
| `supportedFormats` | `dc+sd-jwt` | [Chapter 3](#3-attestation-encoding) |
| `schemaURIs` | `https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json` | [Section 3.2](#32-sd-jwt-vc-based-encoding) |
| `trustedAuthorities` | `openid_federation`, `https://disability-card-issuers.trustregistry.eu` | [Section 5.1](#51-trust-model) |

### 7.3 Versions and changes

- This Rulebook is versioned *major.minor*. Versions before 1.0 are drafts; 1.0 is the first accepted version. The `version` of the catalogue record is the Rulebook version with a patch number.
- A change that existing Relying Parties would misread needs a new version of the attestation type, published under a new `vct` URL: removing or renaming a claim, changing its meaning or encoding, or making an optional claim mandatory. Type metadata 0.2.0 is such a version: it makes the mandatory `picture` of 0.1.0 conditional. Other changes to the rules, such as changing a deadline, need only a new Rulebook version.
- Changes are proposed through the contact address above and decided by the Schema Provider. Within the Findynet Network they follow the Network's change process, which sets the notice members get before a change takes effect. The Commission's implementing acts under Article 9 of the Directive, once adopted, take precedence ([section 7.1](#71-legal-category-and-applicable-law)).
- Attestations of a superseded type version stay valid and verifiable until they expire or are revoked; those of type metadata 0.1.0 follow Rulebook 0.2. Earlier Rulebook versions stay published at their URLs.

### 7.4 Deviations

- **HAIP.** This version doesn't require `x5c`, unlike the SD-JWT VC profile of [HAIP] (ARB_01b), because card issuers' keys are found through the federation ([section 3.2](#32-sd-jwt-vc-based-encoding)). [Section 5.6](#56-transition-to-x509-certificates) describes how attestations become HAIP-compliant.
- **Picture.** Annex I, point 2, of the Directive requires a picture on every card. Until the Directive applies, this Rulebook allows attestations without `picture` for cards without one ([section 2.4](#24-conditional-attributes)).
- **The Findynet Network's rules and the Directive.** No conflict is known. Where this Rulebook sets a rule that both cover, it follows the Directive and the [Delegated Regulation], which are stricter: only designated card issuers issue ([section 5.2](#52-who-may-issue)), every attestation is revocable and its status is updated within 24 hours ([chapter 6](#6-validity-and-revocation)), the attestation carries only the data of the card ([section 2.1](#21-introduction)), and Relying Parties don't retain the presented data ([section 4.6](#46-data-minimisation)). Should a rule of the Network conflict with the Directive, the measures transposing it or the Delegated Regulation, the law prevails.

## 8 References

| Reference | Description |
| --- | --- |
| [Directive] | [Directive (EU) 2024/2841 of the European Parliament and of the Council establishing the European Disability Card and the European Parking Card for persons with disabilities](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202402841) |
| [Delegated Regulation] | [Commission Delegated Regulation (EU) …/… of 1.7.2026 supplementing Directive (EU) 2024/2841 as regards setting the QR code on the physical version of the European Disability Card …, C(2026) 4534](https://data.consilium.europa.eu/doc/document/ST-11772-2026-INIT/en/pdf), with its [Annexes](https://data.consilium.europa.eu/doc/document/ST-11772-2026-ADD-1/en/pdf) |
| [ARF] | [EUDI Wallet Architecture and Reference Framework](https://eudi.dev/latest/) |
| [Topic 12] | [ARF Annex 2, Topic 12: Attestation Rulebooks](https://eudi.dev/latest/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/) |
| [PID Rulebook] | [EUDI Wallet, PID Rulebook](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/main/rulebooks/pid/pid-rulebook.md) |
| [European Digital Identity Regulation] | [Regulation (EU) No 910/2014, as amended by Regulation (EU) 2024/1183](https://eur-lex.europa.eu/eli/reg/2014/910/oj/eng) |
| [GDPR] | [Regulation (EU) 2016/679, General Data Protection Regulation](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) |
| [European Accessibility Act] | [Directive (EU) 2019/882 on the accessibility requirements for products and services](https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng) |
| [EN 301 549] | [ETSI EN 301 549, Accessibility requirements for ICT products and services](https://www.etsi.org/human-factors-accessibility/en-301-549-v3-the-harmonized-european-standard-for-ict-accessibility) |
| [EC TS11] | [EC TS11, Specification of interfaces and formats for the catalogue of attributes and the catalogue of attestations](https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications/blob/main/docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md) |
| [ETSI TS 119 472-1] | [ETSI TS 119 472-1 V1.2.1 (2026-02), Electronic Signatures and Trust Infrastructures (ESI); Profiles for Electronic Attestation of Attributes; Part 1: General requirements](https://www.etsi.org/deliver/etsi_ts/119400_119499/11947201/01.02.01_60/ts_11947201v010201p.pdf) |
| [ETSI EN 319 412-1] | [ETSI EN 319 412-1, Electronic Signatures and Trust Infrastructures (ESI); Certificate Profiles; Part 1: Overview and common data structures](https://www.etsi.org/deliver/etsi_en/319400_319499/31941201/) |
| [LOTL] | [EU List of Trusted Lists](https://ec.europa.eu/tools/lotl/eu-lotl.xml) |
| [VCT] | [European Disability Card SD-JWT VC Type Metadata, 0.2.0](https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json) |
| [SD-JWT VC] | [IETF, SD-JWT-based Verifiable Credentials](https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/) |
| [HAIP] | [OpenID4VC High Assurance Interoperability Profile 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html) |
| [OpenID Federation] | [OpenID Federation 1.0](https://openid.net/specs/openid-federation-1_0.html) |
| [OpenID4VCI] | [OpenID for Verifiable Credential Issuance 1.0](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html) |
| [OpenID4VP] | [OpenID for Verifiable Presentations 1.0](https://openid.net/specs/openid-4-verifiable-presentations-1_0.html) |
| [DIIP] | [Decentralized Identity Interop Profile (DIIP)](https://fidescommunity.github.io/DIIP/) |
| [Token Status List] | [IETF, Token Status List](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/) |
| [OIDC] | [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) |
| [RFC 2397] | [The "data" URL scheme](https://www.rfc-editor.org/rfc/rfc2397) |
| [RFC 3339] | [Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339) |
| [RFC 7519] | [JSON Web Token (JWT)](https://www.rfc-editor.org/rfc/rfc7519) |
| [RFC 7800] | [Proof-of-Possession Key Semantics for JWTs](https://www.rfc-editor.org/rfc/rfc7800) |
| [W3C SRI] | [Subresource Integrity](https://www.w3.org/TR/sri/) |

## Annex A: Open issues

Questions to resolve before version 1.0:

1. **Implementing acts.** The Commission will set the digital version and its technical specifications under Article 9 of the Directive, after consulting persons with disabilities, their organisations and Member State experts (Article 9(4)). This Rulebook follows them once they exist, or is withdrawn.
2. **Governing framework.** The rules of the Findynet Network are not yet published; section 1.2 will name the documents, their versions and clauses, with links, once they are. Once the Directive applies, section 1.2 will point its rows to the Directive, the measures transposing it and the [Delegated Regulation].
3. **Holders without electronic identification.** A card can be applied for on paper, but the digital version requires electronic identification ([section 4.2](#42-identification-of-the-subject)). Whether a card issuer may issue it in another way, for example with a one-time code sent to the holder's address, and at what level of assurance.
4. **Representation and assisted use.** This version defines neither issuing to, nor presentation or revocation requests by, a person authorised to act for the holder ([sections 4.2](#42-identification-of-the-subject), [4.5](#45-verification-by-a-relying-party) and [6.4](#64-revocation-at-the-holders-request)).
5. **Attribute names.** The names follow the [PID Rulebook]'s SD-JWT VC encoding (`date_of_expiry`, `date_of_issuance`, `document_number`, `picture`). Check them against its current version. The QR payload uses other names (`givenName`, `familyName`, `sub`, `exp`).
6. **Trust anchor keys.** How Relying Parties obtain and check the trust anchor's federation keys out of band, and how Findynet Cooperative announces key rotation.
7. **Admission policy.** Findynet Cooperative publishes the admission policy of [section 5.2](#52-who-may-issue), including the forms of government authorisation it accepts from each Member State.
8. **HAIP.** Attestations without `x5c` aren't HAIP-compliant ([section 3.2](#32-sd-jwt-vc-based-encoding)). Wallets and Relying Parties that support only HAIP's key resolution can verify only attestations that carry `x5c` ([section 5.6](#56-transition-to-x509-certificates)).
9. **Metadata parameters.** `edc_issuing_country` and `edc_organization_identifier` are defined only by this Rulebook. Whether they should be registered, or replaced by parameters that OpenID Federation or OpenID4VCI define.
10. **Level of security.** `iso_18045_high` in the catalogue record is a proposal.
11. **Country code.** `issuing_country` is ISO 3166-1 alpha-2, as in the PID, so Greece is `GR`. The card may show the code the EU uses for Greece, `EL`.
12. **Latin characters.** A Member State that makes entries in Bulgarian or Greek must also draw up a version of the card in Latin characters (Annex I, point 10). Whether the digital version carries both, and how, without adding personal data.
13. **Picture.** Format and size of `picture`, for example the requirements for portraits of ISO/IEC 39794-5.
14. **Translations.** The card's name in each language is the one the language versions of the Directive use in Article 7(5), put in the nominative where the sentence inflects it. The claim labels are drafts and need review by native speakers, in particular 'Assistance (A)'.
15. **Back side and QR code.** The card templates draw the front side only. Whether wallets should also show the reverse side, which the issuing Member State designs, and whether the digital version should be able to produce the QR payload.
16. **The letter 'A' in braille.** The templates show 'European Disability Card' in braille but not the 'A' that Annex I, point 8, also asks for in braille, because a template can't show something only when a claim is present.

[Directive]: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202402841
[Delegated Regulation]: https://data.consilium.europa.eu/doc/document/ST-11772-2026-INIT/en/pdf
[ARF]: https://eudi.dev/latest/
[Topic 12]: https://eudi.dev/latest/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/
[PID Rulebook]: https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/main/rulebooks/pid/pid-rulebook.md
[European Digital Identity Regulation]: https://eur-lex.europa.eu/eli/reg/2014/910/oj/eng
[GDPR]: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng
[European Accessibility Act]: https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng
[EN 301 549]: https://www.etsi.org/human-factors-accessibility/en-301-549-v3-the-harmonized-european-standard-for-ict-accessibility
[EC TS11]: https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications/blob/main/docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md
[ETSI TS 119 472-1]: https://www.etsi.org/deliver/etsi_ts/119400_119499/11947201/01.02.01_60/ts_11947201v010201p.pdf
[ETSI EN 319 412-1]: https://www.etsi.org/deliver/etsi_en/319400_319499/31941201/
[LOTL]: https://ec.europa.eu/tools/lotl/eu-lotl.xml
[VCT]: https://disability.digicredential.eu/credentials/0.2.0/EuropeanDisabilityCardVCT.json
[SD-JWT VC]: https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/
[HAIP]: https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html
[OpenID Federation]: https://openid.net/specs/openid-federation-1_0.html
[OpenID4VCI]: https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html
[OpenID4VP]: https://openid.net/specs/openid-4-verifiable-presentations-1_0.html
[DIIP]: https://fidescommunity.github.io/DIIP/
[Token Status List]: https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/
[OIDC]: https://openid.net/specs/openid-connect-core-1_0.html
[RFC 2397]: https://www.rfc-editor.org/rfc/rfc2397
[RFC 3339]: https://www.rfc-editor.org/rfc/rfc3339
[RFC 7519]: https://www.rfc-editor.org/rfc/rfc7519
[RFC 7800]: https://www.rfc-editor.org/rfc/rfc7800
[W3C SRI]: https://www.w3.org/TR/sri/
