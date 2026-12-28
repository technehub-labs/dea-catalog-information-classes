# CR-IC-CAT-14 — CR-024 Controls consumer adoption

| Field | Value |
|---|---|
| Status | Proposed; implementation subject to review and CI qualification |
| Source | `technehub-labs/dea-catalog-information-classes` |
| Target | `technehub-labs/dea-catalog-controls` |
| Depends on | CR-IC-CAT-09, CR-IC-CAT-11 and CR-025 |

## 1. Purpose

Adopt the CR-024 five-field `catalog_ref` contract for the existing InformationClass-owned `mandated_controls[]` relationships. Preserve all InformationClass identities, relationship instances and obligation text.

## 2. Owner-confirmed declarations

The source selector is `entities/v1-alpha/*/*.yaml` for canonical InformationClass records. Identity is `id`; lifecycle is `lifecycle_status`; approval is `governance.approval_status`; admission/provenance evidence is `metadata.established_by`. Production source eligibility requires active/approved plus applicable CR-024 gates.

The target selector is `entities/v1-alpha/dea:control-*/dea:control-*.yaml`. Identity is `id`; lifecycle is `lifecycle_status`; no separate admission or approval field applies. Active Controls are eligible subject to CR-024 gates.

Owner confirmations: [Information Classes issue #19](https://github.com/technehub-labs/dea-catalog-information-classes/issues/19#issuecomment-8135908230) and [Controls issue #3](https://github.com/technehub-labs/dea-catalog-controls/issues/3#issuecomment-8135908619).

## 3. Embedded relationship contract

Each existing `mandated_controls[]` entry preserves its obligation `requirement` and replaces the bare `control` identifier with a five-field `catalog_ref`:

```yaml
catalog_ref:
  catalog: urn:opendea:catalog:controls
  pinned_version: git-43664b432bc44f81b67a2649ec25fa220b254e05
  entity_id: dea:control-need-to-know-access
  lifecycle_status: active
  role: guardrail
```

The relationship remains one-way InformationClass → Control. No target-side back-reference or reverse index is introduced. The existing reconciliation registry remains derived evidence, not relationship authority.

## 4. Immutable bootstrap pair

Pinned and current both use label `git-43664b432bc44f81b67a2649ec25fa220b254e05` and exact SHA `43664b432bc44f81b67a2649ec25fa220b254e05`. The label is a governance traceability identifier, not a release, tag or semantic version. Historical pin remains immutable; a later current revision requires separate owner approval.

## 5. Population and acceptance

The approved source baseline contains eight active/approved InformationClass records, 27 relationship instances and 20 distinct Control IDs. All 20 target records resolve and are active at the approved Controls SHA. The implementation preserves the 27 relationship instances and obligation text; it does not create, remove or reverse relationships.

The consumer workflow validates all eight source records, prepares and verifies both exact target checkouts, runs the central CR-024 validator and requires 27 resolved references, 20 distinct targets, zero errors/warnings/findings, no pin drift, no revalidation requirement and preserved rooted identity. A zero-reference scan is not acceptance evidence.
