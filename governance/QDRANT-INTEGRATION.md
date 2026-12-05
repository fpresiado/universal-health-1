# Qdrant integration contract v1

Repository boundary: tools.export_claims.export returns deterministic, vector-free claim objects. It never connects to Qdrant. custom-ai owns the embedding model, database client and runtime authentication. No live Qdrant integration is claimed.

Deployment inputs: authenticated owner-approved canonical manifest SHA-256 (UTF-8 JSON, sorted keys, compact separators, ensure_ascii=false); independently verified snapshot commit; immutable repository snapshot; trusted current date. Reject missing or mismatched inputs. Source and safety references must be independently checked before approval. Do not trust a digest generated from an unapproved manifest.

Each exported object contains UUIDv5 id, text and payload. Embed text with a pinned model/revision; validate vector dimension and finite values. Upsert id, vector and unchanged payload into a new versioned staging collection. Record embedding revision, vector dimension, distance metric and manifest digest. Never mix embedding revisions or manifests in a collection. Payload fields include record_id, claim_id, claim (including population, jurisdiction, evidence and limitations), sources (full source metadata), record_sha256, source_commit, manifest_sha256, expires and scope.

Acceptance: point count equals export count; unique IDs; all payloads retain provenance; each vector matches configured dimension; no draft or legacy content; retrieval filters enforce educational scope, active manifest digest and expiration; explicit population/jurisdiction applicability checks occur before rendering. Search must preserve uncertainty and conflicting claims. Expired or withdrawn releases are disabled, not silently served. Promote only after acceptance by atomically switching the application collection alias; retain previous approved collection for rollback only while valid. Fail closed on errors. No patient data in this repository. No hosted embedding service by default.

Live database ingestion, embedding quality, latency, retrieval safety, alias switching and rollback must be tested in custom-ai. This repository provides export code and unit tests, not evidence of a running Qdrant service.
