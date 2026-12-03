# Attestation Rulebook for attestations of type European Disability Card

| Version | Date | Status | Changes |
| --- | --- | --- | --- |
| 0.1 | 2026-12-03 | Draft, not accepted | First draft. |

**Schema Provider:** Findynet Cooperative

**Contact and feedback:** [github.com/FindyFi/disability-vct/issues](https://github.com/FindyFi/disability-vct/issues)

**Machine-readable schema:** [`schema-meta.json`](schema-meta.json) (the `SchemaMeta` record of [EC TS11], section 4.3)

> **Status.** This Rulebook is a draft by the Schema Provider. It is not the digital version of the European Disability Card that the European Commission will set by implementing acts under Article 9 of [Directive (EU) 2024/2841][Directive], and it doesn't prejudge them. It shows how the card can be issued to a EUDI Wallet today, with the data set that the Directive and the [Delegated Regulation] already fix, and it is meant as input to that work.

## 1 Introduction

### 1.1 Document scope and purpose

This Rulebook specifies the attestation type *European Disability Card*: the digital version of the European Disability Card of [Directive (EU) 2024/2841][Directive] (the Directive), issued to a EUDI Wallet as an IETF SD-JWT VC.

The European Disability Card is proof of a disability status, or of an entitlement to specific services based on a disability, recognised by the competent authorities of the holder's Member State of residence (Article 1(a) and Article 4(a) of the Directive). Cards issued by one Member State are recognised in all Member States (Article 7(2)). A holder visiting another Member State gets the special conditions or preferential treatment, such as reduced fares or free entry, that the host Member State offers to its own persons with disabilities (Article 5).

The Directive requires the card to be issued as a physical card following the format of its Annex I, and to be complemented by an accessible digital version once the Commission has laid down the technical specifications (Article 7(5)). Persons with disabilities can ask for the physical card, the digital version or both. The Directive's timeline, counted from its entry into force:

| When | What | Directive |
| --- | --- | --- |
| 30 months | Member States adopt and publish their transposition measures. | Article 21(1) |
| 42 months | Member States apply those measures, and the physical card carries the QR code of the Delegated Regulation. | Article 21(1), Article 7(1) |
| not fixed | The Commission sets the digital version and its common technical specifications by implementing acts, including its use in a digital identity wallet at Union level. | Article 9 |

The Commission adopted the [Delegated Regulation] on the QR code of the physical card on 1 July 2026 (C(2026) 4534). This Rulebook uses the same data set for the digital version, so that a card and its digital version say the same thing.

The [SD-JWT VC Type Metadata][VCT] published at the `vct` URL in [section 3.2](#32-sd-jwt-vc-based-encoding) carries the display information: the card's name and description in the 24 official languages of the Union, labels for each claim, and a card template per language that draws the front side of the card of Annex I. This Rulebook adds the rules the type metadata can't express.

The European Parking Card for persons with disabilities (Article 8 and Annex II of the Directive) is out of scope.

### 1.2 Document structure

Chapter 2 defines the attributes and metadata independently of an encoding. Chapter 3 specifies the SD-JWT VC encoding, the only one this version defines, and the card template. Chapters 4 to 6 cover usage, trust anchors and revocation, and chapter 7 compliance. Annex A lists the open issues of this draft.

### 1.3 Key words

This document uses the capitalised key words 'SHALL', 'SHOULD' and 'MAY' as specified in RFC 2119, i.e., to indicate requirements, recommendations and options specified in this document. In addition, 'must' (non-capitalised) is used to indicate an external constraint, i.e., a requirement that is not mandated by this document, but, for instance, by an external document. The word 'can' indicates a capability, whereas other words, such as 'will', and 'is' or 'are' are intended as statements of fact.

### 1.4 Terminology

This document uses the terminology of the [ARF] and the definitions of Article 3 of the Directive. In addition:

- **Card:** the physical version of the European Disability Card, in the format of Annex I to the Directive.
- **Digital version:** an attestation of the type this Rulebook specifies.
- **Card issuer:** the competent authority or body that a Member State designates to issue, renew and withdraw the card (Article 12(1) of the Directive). It is the controller of the personal data (Article 7(3)).
- **Letter 'A':** the optional marking of Annex I, point 8, that the card entitles the holder to be accompanied by one or more personal assistants or other accompanying or assisting persons, or by assistance animals, or that the holder has an increased need for support, in accordance with national law or practice.
- **QR payload:** the data that the QR code on the card carries under Annex I to the [Delegated Regulation].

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

An attestation of this type SHALL NOT contain any other personal data. In particular, it SHALL NOT contain the type, nature, cause or degree of the holder's disability, a diagnosis or other health data, the content of the national disability certificate, card or decision on which the card is based, which of the grounds of Annex I, point 8, the letter 'A' is based on, or a national identification number. Issuers SHALL NOT add claims for such data, under any name.

Holding a European Disability Card is itself information about the holder's health. A presentation of any attestation of this type tells the Relying Party that the holder has a recognised disability status, even if it discloses no other claim. Issuers, Wallet Providers and Relying Parties process it as data concerning health ([GDPR], Article 9).

The attribute names are those the [PID Rulebook] uses in its SD-JWT VC encoding for the same data, so that a Relying Party can compare them with a PID. `assistance` is specific to this type.

Regarding ARB_12 of [Topic 12]: see [section 2.6](#26-optional-metadata) for the `category` claim.

### 2.2 Mandatory attributes

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `given_name` | The holder's forename(s), as printed on the card. | string | `Alexandra Maria` |
| `family_name` | The holder's surname(s), as printed on the card. | string | `Example` |
| `birthdate` | The holder's date of birth. | full-date ([RFC 3339]) | `1985-04-23` |
| `picture` | The picture of the holder, the same as on the card. | data URL ([RFC 2397]) of a JPEG image | `data:image/jpeg;base64,/9j/4AAQ…` |
| `document_number` | The serial or file number of the card, at most 24 characters. It SHOULD be the number printed on the holder's card, if they have one. | string | `EDC0042117` |
| `date_of_issuance` | The date the card was issued or last renewed. | full-date | `2026-11-16` |
| `date_of_expiry` | The last day the card is valid (Article 7(6) of the Directive). | full-date | `2031-11-15` |
| `issuing_country` | The Member State that issued the card. | ISO 3166-1 alpha-2 code | `FI` |

The values SHALL be those of the card issuer's records for the card. Text SHALL be UTF-8 in Unicode Normalization Form C, without transliteration, as the [Delegated Regulation] requires for the QR payload.

### 2.3 Optional attributes

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `assistance` | The letter 'A' (Annex I, point 8). Present, with the value `A`, if and only if the holder's card carries the letter 'A'. | string, the only value is `A` | `A` |
| `issuing_authority` | The name of the card issuer. | string | `Example Disability Card Authority` |

`assistance` says only that the card carries the letter 'A'. What it entitles the holder to, for example free entry for a personal assistant, follows from the law and practice of the Member State where the holder uses the card (Article 5(2) of the Directive).

### 2.4 Conditional attributes

None.

### 2.5 Mandatory metadata

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `vct` | The attestation type, see [section 3.2](#32-sd-jwt-vc-based-encoding). | URI | `https://disability.digicredential.eu/credentials/0.1.0/EuropeanDisabilityCardVCT.json` |
| `iss` | The card issuer, identified by the certificate in [chapter 5](#5-trust-anchors). | URI | `https://edc.example.org` |
| `exp` | End of validity of the attestation. It SHALL NOT be later than the end of `date_of_expiry`. | number (seconds since the epoch) | `1952553599` |
| `status` | Status information for revocation ([chapter 6](#6-revocation)). | object | `{"status_list": {"idx": 2087, "uri": "https://edc.example.org/status/1"}}` |
| `cnf` | The public key of the Wallet Unit the attestation is bound to ([chapter 4](#4-attestation-usage)). | JWK | `{"jwk": {"kty": "EC", "crv": "P-256", …}}` |

### 2.6 Optional metadata

| Data Identifier | Definition | Data type | Example value |
| --- | --- | --- | --- |
| `vct#integrity` | Integrity hash of the type metadata ([W3C SRI]). It SHOULD be present. | string | `sha256-…` |
| `iat` | When the attestation was issued. | number | `1794819600` |
| `nbf` | Start of validity of the attestation. | number | `1794819600` |
| `category` | The category of the attestation, as [ETSI TS 119 472-1] requires for QEAA and PuB-EAA (requirement EAA-5.2.2.1-01). An issuer that issues the attestation as a QEAA or a PuB-EAA ([section 5](#5-trust-anchors)) SHALL include it. | as in [ETSI TS 119 472-1] | |

An attestation of this type SHALL NOT carry `jti` or any other identifier that can't be withheld, because Relying Parties could use it to link the holder's presentations. `document_number` identifies the card, and the holder can withhold it.

### 2.7 Conditional metadata

None.

## 3 Attestation encoding

### 3.1 ISO/IEC 18013-5-compliant encoding

This version of the Rulebook doesn't define an ISO/IEC 18013-5 (mdoc) encoding.

The QR payload of the [Delegated Regulation] follows the mdoc data model, with document type `eu.edc` and namespace `eu.edc`, for a static payload printed on the card. The column *QR payload* of [section 2.1](#21-introduction) maps its elements to the attributes of this Rulebook. An mdoc encoding of the digital version is expected from the implementing acts under Article 9 of the Directive, and a later version of this Rulebook will follow it.

### 3.2 SD-JWT VC-based encoding

An attestation of this type SHALL be an SD-JWT VC as specified in [SD-JWT VC], with the JWT header `typ` `dc+sd-jwt`. It SHALL comply with the SD-JWT VC profile of [HAIP].

The Verifiable Credential Type is:

```text
https://disability.digicredential.eu/credentials/0.1.0/EuropeanDisabilityCardVCT.json
```

The URL is unique by construction (ARB_05), and the [Type Metadata][VCT] it resolves to doesn't change: changes are published as a new version under a new URL. Issuers SHOULD pin it with `vct#integrity`.

Each attribute of chapter 2 is encoded as a top-level claim of the same name. Dates are strings in the RFC 3339 `full-date` format `YYYY-MM-DD`.

#### Selective disclosure

Following ARB_30:

- The claims that identify the holder or the card, `given_name`, `family_name`, `birthdate`, `picture` and `document_number`, SHALL be selectively disclosable. A holder can then prove a valid card without revealing who they are, and show the picture to prove that the card is theirs without revealing their name.
- `assistance` and `issuing_authority` SHALL be selectively disclosable. `issuing_authority` can reveal where the holder lives, for example when cards are issued regionally.
- `date_of_issuance`, `date_of_expiry` and `issuing_country` SHALL NOT be selectively disclosable. A Relying Party always learns when the card expires and which Member State issued it.
- The metadata of sections 2.5 and 2.6 SHALL NOT be selectively disclosable, as [SD-JWT VC] requires for `iss`, `nbf`, `exp`, `cnf`, `vct`, `vct#integrity` and `status`. The same applies to `iat` and `category`.

The type metadata records these rules as `"sd": "allowed"` and `"sd": "never"`.

#### Claims registered with IANA

| Data Identifier | Attribute identifier | Encoding format | Reference/Notes | Disclosable |
| --- | --- | --- | --- | --- |
| `given_name` | `given_name` | string | [OIDC], section 5.1 | MUST |
| `family_name` | `family_name` | string | [OIDC], section 5.1 | MUST |
| `birthdate` | `birthdate` | string | [OIDC], section 5.1 | MUST |
| `picture` | `picture` | string | [OIDC], section 5.1. A data URL, as in the [PID Rulebook], not a link to a picture. | MUST |
| `iss` | `iss` | string | [RFC 7519], section 4.1.1 | MUST NOT |
| `iat` | `iat` | number | [RFC 7519], section 4.1.6 | MUST NOT |
| `nbf` | `nbf` | number | [RFC 7519], section 4.1.5 | MUST NOT |
| `exp` | `exp` | number | [RFC 7519], section 4.1.4 | MUST NOT |
| `cnf` | `cnf` | object | [RFC 7800] | MUST NOT |
| `vct` | `vct` | string | [SD-JWT VC] | MUST NOT |
| `vct#integrity` | `vct#integrity` | string | [SD-JWT VC] | MUST NOT |
| `status` | `status` | object | [Token Status List] | MUST NOT |

#### Private names specific to this attestation type

Following ARB_06b, the following claim names are Private Names specific to this attestation type. All but `assistance` have the names and semantics the [PID Rulebook] gives them for a PID.

| Data Identifier | Attribute identifier | Encoding format | Notes | Disclosable |
| --- | --- | --- | --- | --- |
| `document_number` | `document_number` | string | The card's serial or file number | MUST |
| `date_of_issuance` | `date_of_issuance` | string | full-date | MUST NOT |
| `date_of_expiry` | `date_of_expiry` | string | full-date | MUST NOT |
| `issuing_country` | `issuing_country` | string | ISO 3166-1 alpha-2 | MUST NOT |
| `issuing_authority` | `issuing_authority` | string | | MUST |
| `assistance` | `assistance` | string | Only the value `A` | MUST |
| `category` | `category` | as in [ETSI TS 119 472-1] | | MUST NOT |

Relying Parties SHALL ignore claims they don't understand. Issuers SHALL NOT add other claims that carry personal data ([section 2.1](#21-introduction)).

#### Card template

The type metadata gives a card template for each of the 24 official languages of the Union. Each draws the front side of the card as Annex I to the Directive shows it, at ID-1 size: dark blue (RGB 0, 68, 148) and light blue (RGB 0, 110, 183), the country code in the circle of 12 stars, 'European Disability Card' in English and in the template's language in Arial or another sans-serif font, the same words in braille with the Marburg code dimensions, the letter 'A', a picture area and the six data fields, each labelled in the template's language and in English.

A template can't show the picture, because SD-JWT VC allows placeholders only in text. The picture area shows a silhouette, and wallets show the `picture` claim beside the card. The letter 'A' is shown when `assistance` is disclosed. Each template has a title and a description, filled with the claims, for screen readers.

Wallets show the template in the user's language. Annex I, point 10, asks the physical card to show its entries in English and in an official language of the issuing Member State. A template can't depend on a claim, so the second language of the digital card is the user's.

#### Example

The repository's [example credential](../../../examples/sd-jwt-vc/european-disability-card-claims.json) shows the claims before signing, and [`european-disability-card.sd-jwt`](../../../examples/sd-jwt-vc/european-disability-card.sd-jwt) the issued SD-JWT VC. The claims before signing, with the picture shortened and the claims the issuer adds when signing:

```json
{
  "vct": "https://disability.digicredential.eu/credentials/0.1.0/EuropeanDisabilityCardVCT.json",
  "vct#integrity": "sha256-…",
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

## 4 Attestation usage

### 4.1 Holder binding

The attestation SHALL be bound to a key of the Wallet Unit with a `cnf` claim. The key SHALL be one whose possession the Wallet Unit proved during issuance ([OpenID4VCI] proof of possession). A Relying Party SHALL require a Key Binding JWT and SHALL reject a presentation without one. Binding keeps the attestation from being copied to another wallet; the holder gets it again in a new wallet by asking the card issuer.

### 4.2 Checking that the card is the holder's

A card is used in person: the holder shows it at a ticket office, an entrance or to a conductor. The physical card shows the picture for the person checking it to compare with the person in front of them, and the digital version does the same. A Relying Party that needs to know that the card belongs to the person presenting it SHOULD request `picture` and compare it with that person. It MAY instead check the name against a PID presented in the same transaction.

Many services need no more than that: a valid card from any Member State, that it is the presenter's, and for some, whether the letter 'A' is on it. Such a Relying Party SHOULD request only `date_of_expiry`, `issuing_country`, `picture` and, where its special conditions extend to accompanying persons or assistance animals, `assistance`. It SHOULD NOT request `given_name`, `family_name`, `birthdate` or `document_number` unless it needs them, for example `birthdate` for conditions that also depend on age. The [example DCQL query](../../../examples/dcql-query.json) asks for the picture and the letter 'A', or only the picture if the holder has no 'A'.

A presentation without `assistance` doesn't show that the card has no letter 'A': the holder may have withheld it.

### 4.3 Who can request the attestation

The personal data of the digital version must be readable only by authorised users (Article 7(5) of the Directive). A Relying Party SHALL be registered under the [European Digital Identity Regulation], with a registration that lists the attributes of this type it intends to request. Wallet Units SHALL show the user which Relying Party asks for the attestation and which claims before presenting it.

The attestation is meant for any Relying Party that offers special conditions or preferential treatment to persons with disabilities: public authorities and private operators of services, passenger transport, and other activities and facilities (Article 2(1) of the Directive). Beyond registration, this Rulebook places no restriction on which Relying Parties may request it.

### 4.4 Data protection

Following the rules the [Delegated Regulation] sets for reading the QR code (Article 7(2) and (3)):

- A Relying Party SHALL NOT retain the presented claims after it has verified them and given the holder the special conditions, unless Union or national law requires it.
- Verifying a presentation SHALL NOT notify the card issuer. Status lists ([chapter 6](#6-revocation)) are fetched without identifying the attestation being checked.

### 4.5 Representation and assisted use

A card can be applied for by an authorised person on the holder's behalf (Article 7(4) of the Directive), and some holders need someone else to operate their wallet. This version of the Rulebook doesn't define how a representative presents the holder's attestation. See Annex A.

### 4.6 Level of security

The attestation is issued after the card issuer has established the holder's identity, for example with a PID, to the level it uses for issuing the card. Accordingly, the catalogue record gives the level of security `iso_18045_high`.

## 5 Trust anchors

The issuer of an attestation of this type SHALL be a card issuer of the Member State of residence, or a body acting on its behalf. The card issuer remains the controller of the personal data (Article 7(3) of the Directive).

An attestation of this type SHALL be issued as a qualified electronic attestation of attributes (QEAA) or as an electronic attestation of attributes issued by or on behalf of a public sector body responsible for an authentic source (PuB-EAA) under the [European Digital Identity Regulation], according to how the Member State organises its card issuers.

- The issuer SHALL sign the attestation with a key whose certificate it puts in the `x5c` header of the JWT, as [HAIP] requires. The certificate SHALL be the one the [European Digital Identity Regulation] requires for the category, identifying the card issuer by name.
- A Relying Party SHALL validate the certificate chain to a trust anchor in the trusted list for the category, reached from the [EU List of Trusted Lists][LOTL], and SHALL reject an attestation whose certificate doesn't validate.
- The [Delegated Regulation] requires each Member State to notify the Commission of its card issuers, with the certificates of the qualified electronic seals that seal the QR codes of their cards (Article 6(2) and Annex III), and the Commission publishes that information. A Relying Party SHOULD check that the issuer of the attestation is a notified card issuer. A card issuer MAY sign the digital version with the same qualified electronic seal certificate it uses for the QR codes.

In the catalogue of attestations, this trust model is recorded as a `TrustAuthority` with `frameworkType` `etsi_tl` ([EC TS11], section 4.3.3).

## 6 Revocation

A card can be withdrawn (Article 7(3) of the Directive), and its validity can last many years (Article 7(6)). The attestation SHALL therefore be revocable:

- The issuer SHALL include a `status` claim referring to an [IETF Token Status List][Token Status List].
- The issuer SHALL revoke the attestation when the card is withdrawn, when the holder's disability status or entitlement on which the card is based ends, and when the holder asks for it, for example because they lost the device. When a card is renewed, the attestation SHALL be revoked and a new one issued. The issuer SHALL update the status list within 24 hours of the revocation, as the [Delegated Regulation] requires for the revocation lists of cards (Article 6(3)).
- A Relying Party SHALL check the status before accepting the attestation.
- `exp` SHALL NOT be later than the end of `date_of_expiry`. An issuer MAY issue attestations with a shorter validity, renewing them before they expire. With batches of attestations that differ only in their status index, this also makes the holder's presentations harder to link.

## 7 Compliance

- **Legal basis:** the digital version of the European Disability Card, Article 7(5) of [Directive (EU) 2024/2841][Directive], with the data fields of its Annex I. Draft, pending the implementing acts under Article 9.
- **Legal category:** QEAA or PuB-EAA under the [European Digital Identity Regulation] ([chapter 5](#5-trust-anchors)).
- **Data protection:** the attestation contains only the data of Annex I to the Directive ([section 2.1](#21-introduction)) and is processed as data concerning health under the [GDPR].
- **Accessibility:** the Directive requires an *accessible* digital version (Article 7(5)). The type metadata gives the card's name and claim labels in the 24 official languages of the Union, and the card templates follow the colours and contrast of Annex I and have a text alternative. Wallets SHOULD present the attestation in accordance with the accessibility requirements for services of [Directive (EU) 2019/882][European Accessibility Act], for example as met by [EN 301 549].
- **Format:** SD-JWT VC ([SD-JWT VC]) with the profile of [HAIP], issued over [OpenID4VCI] and presented over [OpenID4VP].
- **Trust model:** EU trusted lists ([chapter 5](#5-trust-anchors)).
- **Catalogue record:** the `SchemaMeta` record in [`schema-meta.json`](schema-meta.json) follows the data model of [EC TS11], Annex A.2.

## 8 References

| Reference | Description |
| --- | --- |
| [Directive] | [Directive (EU) 2024/2841 of the European Parliament and of the Council establishing the European Disability Card and the European Parking Card for persons with disabilities](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202402841) |
| [Delegated Regulation] | [Commission Delegated Regulation (EU) …/… of 1.7.2026 supplementing Directive (EU) 2024/2841 as regards setting the QR code on the physical version of the European Disability Card …, C(2026) 4534](https://data.consilium.europa.eu/doc/document/ST-11772-2026-INIT/en/pdf), with its [Annexes](https://data.consilium.europa.eu/doc/document/ST-11772-2026-ADD-1/en/pdf) |
| [ARF] | [EUDI Wallet Architecture and Reference Framework](https://eudi.dev/latest/) |
| [Topic 12] | [ARF Annex 2, Topic 12: Attestation Rulebooks](https://eudi.dev/latest/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/) |
| [PID Rulebook] | [ARF Annex 3.01, PID Rulebook](https://eu-digital-identity-wallet.github.io/eudi-doc-architecture-and-reference-framework/latest/annexes/annex-3/annex-3.01-pid-rulebook/) |
| [European Digital Identity Regulation] | [Regulation (EU) No 910/2014, as amended by Regulation (EU) 2024/1183](https://eur-lex.europa.eu/eli/reg/2014/910/oj/eng) |
| [GDPR] | [Regulation (EU) 2016/679, General Data Protection Regulation](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) |
| [European Accessibility Act] | [Directive (EU) 2019/882 on the accessibility requirements for products and services](https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng) |
| [EN 301 549] | [ETSI EN 301 549, Accessibility requirements for ICT products and services](https://www.etsi.org/human-factors-accessibility/en-301-549-v3-the-harmonized-european-standard-for-ict-accessibility) |
| [EC TS11] | [EC TS11, Specification of interfaces and formats for the catalogue of attributes and the catalogue of attestations](https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications/blob/main/docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md) |
| [ETSI TS 119 472-1] | [ETSI TS 119 472-1 V1.2.1 (2026-02), Electronic Signatures and Trust Infrastructures (ESI); Profiles for Electronic Attestation of Attributes; Part 1: General requirements](https://www.etsi.org/deliver/etsi_ts/119400_119499/11947201/01.02.01_60/ts_11947201v010201p.pdf) |
| [LOTL] | [EU List of Trusted Lists](https://ec.europa.eu/tools/lotl/eu-lotl.xml) |
| [VCT] | [European Disability Card SD-JWT VC Type Metadata, 0.1.0](https://disability.digicredential.eu/credentials/0.1.0/EuropeanDisabilityCardVCT.json) |
| [SD-JWT VC] | [IETF, SD-JWT-based Verifiable Credentials](https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/) |
| [HAIP] | [OpenID4VC High Assurance Interoperability Profile 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html) |
| [OpenID4VCI] | [OpenID for Verifiable Credential Issuance 1.0](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html) |
| [OpenID4VP] | [OpenID for Verifiable Presentations 1.0](https://openid.net/specs/openid-4-verifiable-presentations-1_0.html) |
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
2. **Attribute names.** The names follow the [PID Rulebook]'s SD-JWT VC encoding (`date_of_expiry`, `date_of_issuance`, `document_number`, `picture`). Check them against its current version. The QR payload uses other names (`givenName`, `familyName`, `sub`, `exp`).
3. **Legal category and certificates.** Whether card issuers issue the digital version as QEAA or PuB-EAA, which certificate signs it, and whether the notified card issuers of the [Delegated Regulation] are the right list for Relying Parties to check. The `category` claim's value isn't given here.
4. **Level of security.** `iso_18045_high` in the catalogue record is a proposal.
5. **Country code.** `issuing_country` is ISO 3166-1 alpha-2, as in the PID, so Greece is `GR`. The card may show the code the EU uses for Greece, `EL`.
6. **Latin characters.** A Member State that makes entries in Bulgarian or Greek must also draw up a version of the card in Latin characters (Annex I, point 10). Whether the digital version carries both, and how, without adding personal data.
7. **Representation and assisted use** ([section 4.5](#45-representation-and-assisted-use)).
8. **Picture.** Format and size of `picture`, for example the requirements for portraits of ISO/IEC 39794-5.
9. **Translations.** The card's name in each language is the one the language versions of the Directive use in Article 7(5), put in the nominative where the sentence inflects it. The claim labels are drafts and need review by native speakers, in particular 'Assistance (A)'.
10. **Back side and QR code.** The card templates draw the front side only. Whether wallets should also show the reverse side, which the issuing Member State designs, and whether the digital version should be able to produce the QR payload.
11. **The letter 'A' in braille.** The templates show 'European Disability Card' in braille but not the 'A' that Annex I, point 8, also asks for in braille, because a template can't show something only when a claim is present.

[Directive]: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202402841
[Delegated Regulation]: https://data.consilium.europa.eu/doc/document/ST-11772-2026-INIT/en/pdf
[ARF]: https://eudi.dev/latest/
[Topic 12]: https://eudi.dev/latest/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/
[PID Rulebook]: https://eu-digital-identity-wallet.github.io/eudi-doc-architecture-and-reference-framework/latest/annexes/annex-3/annex-3.01-pid-rulebook/
[European Digital Identity Regulation]: https://eur-lex.europa.eu/eli/reg/2014/910/oj/eng
[GDPR]: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng
[European Accessibility Act]: https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng
[EN 301 549]: https://www.etsi.org/human-factors-accessibility/en-301-549-v3-the-harmonized-european-standard-for-ict-accessibility
[EC TS11]: https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications/blob/main/docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md
[ETSI TS 119 472-1]: https://www.etsi.org/deliver/etsi_ts/119400_119499/11947201/01.02.01_60/ts_11947201v010201p.pdf
[LOTL]: https://ec.europa.eu/tools/lotl/eu-lotl.xml
[VCT]: https://disability.digicredential.eu/credentials/0.1.0/EuropeanDisabilityCardVCT.json
[SD-JWT VC]: https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/
[HAIP]: https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html
[OpenID4VCI]: https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html
[OpenID4VP]: https://openid.net/specs/openid-4-verifiable-presentations-1_0.html
[Token Status List]: https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/
[OIDC]: https://openid.net/specs/openid-connect-core-1_0.html
[RFC 2397]: https://www.rfc-editor.org/rfc/rfc2397
[RFC 3339]: https://www.rfc-editor.org/rfc/rfc3339
[RFC 7519]: https://www.rfc-editor.org/rfc/rfc7519
[RFC 7800]: https://www.rfc-editor.org/rfc/rfc7800
[W3C SRI]: https://www.w3.org/TR/sri/
