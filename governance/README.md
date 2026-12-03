# Medical knowledge governance

Status: proposed; not clinical approval.

## Ownership
- Medical research agent: clinical content, evidence extraction, coverage inventory and correction proposals on a separate research branch.
- Future: repository schemas, governance, validation and independent technical QA on future/medical-governance.
- custom-ai: local ingestion and retrieval in its own project.
- fm-manager: website and public claims in its own project.

## Release gates
Research draft → source checked → clinical review required → qualified clinical review → safety testing → release approval. AI review cannot substitute for qualified clinical review. Existing content is unverified unless supported by documented review evidence. Never expose unapproved material as approved clinical guidance.

Every clinical claim must identify its source, applicable population, jurisdiction, effective date, evidence limitations and review state. Preserve conflicting guidance and distinguish traditional use from demonstrated efficacy. Record source licensing before reuse. Never store patient-identifiable information in this public repository.

## Migration
Preserve existing branch histories. Inventory all paths and blob hashes before consolidation; resolve collisions explicitly and verify content preservation. Do not merge unreviewed content into a production release. Canonical main is a proposed target, not an accomplished migration.

## Initial safety queue
Prioritize pediatric fever, safe sleep, immunization schedules, medication doses, pregnancy, emergency triage and women's-health staging/diagnostic guidance. These are audit targets, not validated corrections.
