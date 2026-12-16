# CONN-TWENTY-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [x] T001 [US1] CONN-TWENTY-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US2] CONN-TWENTY-MCP-CONNECTOR-CONTENT-R002 Surface completeness.
- [x] T003 [US1] CONN-TWENTY-MCP-CONNECTOR-CONTENT-R003 Pack extends only the core ontology.
- [ ] T004 [US1] CONN-TWENTY-MCP-CONNECTOR-CONTENT-R004 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T005 [US1] CONN-TWENTY-MCP-CONNECTOR-CONTENT-R005 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T006 [US1] CONN-TWENTY-MCP-CONNECTOR-CONTENT-R006 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
