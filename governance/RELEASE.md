# Release policy

The current product scope is source-backed educational medical information, not independently clinician-certified advice. Source verification and technical testing do not establish clinical validation.

Draft and legacy content are excluded from user-facing retrieval. Educational release requires claim-level source verification, current applicability, licensing checks, safety testing, and a version-pinned release manifest approved by the owner. High-risk personalized dosing, diagnosis and treatment recommendations are outside this release scope. Clinical approval labels require actual independent qualified review; none is assumed. Expired, withdrawn and superseded content must be excluded. No patient data in this public repository.

Default deny user-facing ingestion unless integrity checks pass, the manifest digest is authenticated by the owner through an independent trusted channel, the deployed snapshot matches the pinned commit, all source and safety references are verified, and runtime acceptance tests pass. Invoke the integrity-only CLI with `python -m tools.verify_release`. A successful integrity check alone never permits release. No release is authorized by this document alone.
