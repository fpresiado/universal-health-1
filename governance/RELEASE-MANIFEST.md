# Educational release manifest

No release manifest is currently authorized. The integrity verifier checks record hashes, structural validity, expiration, scope and presence of verification references. It does not authenticate the owner or verify the truth of cited evidence. User-facing ingestion remains disabled until those references are authenticated and the source commit is independently matched to the deployed snapshot.

The manifest at release/manifest.json must include scope (educational), source_commit (40-character Git SHA), owner_approval_reference, and a nonempty records array. Each entry includes path under records/, sha256, source_check_reference, safety_test_reference, and expires (ISO date). Only source_checked records are eligible. Never manufacture references or use synthetic test records in production. Legacy content is excluded.
