# Migration protocol

1. Pin each source branch to its commit SHA; enumerate paths, modes and blob hashes.
2. Preserve original histories and map each original path to a destination under legacy/<branch>/ until reviewed.
3. Verify every copied blob against its source SHA; report missing files and collisions.
4. Keep legacy content excluded from approved retrieval and publication.
5. Convert records on research branches using the schema; retain source provenance and original paths.
6. Review migration diff and validation output before merging. Never delete source branches as part of migration.

No migration has yet been verified. Existing branches remain authoritative for their original content.
