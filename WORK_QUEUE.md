# Work queue

- [x] Establish separate governance branch and draft PR.
- [x] Add initial schema and structural validator; initial CI success recorded.
- [x] Implement release integrity verifier and regression tests; CI runs 47329286300 and 47329289320 succeeded for commit 713f636f47cfecfedd6c45f9f0fdd1c64d42ff49.
- [x] Harden release verifier and reconcile release policy/safety queue; CI 47345585445 passed. Final cross-document audit remains in final regression task.
- [x] Verify Qdrant export tests and complete repository-side integration contract. CI 47345585445: 23 tests passed; live deployment excluded.
- [ ] Execute and verify lossless legacy consolidation.
- [ ] Implement deterministic medical index and coverage inventory.
- [ ] Run final technical regression and audit.
- [!] Production authorization | recommendation: owner approves an authenticated manifest only after source verification, licensing and runtime safety tests; keep ingestion disabled until then.
- [!] Live Qdrant deployment | recommendation: custom-ai owner runs integration tests in the actual local environment; no production credentials in this repository.
