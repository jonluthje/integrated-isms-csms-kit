# Release v1.0

Transmission edition. Workbook schema 1.11. Document titles and file names carry the content edition, Core v1.6.

An integrated information and cyber security management system for critical infrastructure operators: one ISO/IEC 27001:2022 management system across IT and OT, ISO 22301 for resilience and IEC 62443 for the OT programme, with every requirement cited to its published source. Every artefact is completed for a synthetic reference operator (Reference Transmission Operator).

## In this edition

| Folder | What it holds |
| --- | --- |
| 00 Start here | Executive overview (two pages, read first), practitioner session and kit walkthrough decks |
| 01 Method | Risk method, framework harmonisation specification, standards map, glossary, citation register |
| 02 Workbook | Blank master workbook and the reference operator's worked workbook |
| 03 Operating documents | Policy, handbook, incident response, CIRMP chapter and the other operating documents |
| 04 Assurance | Assurance framework, framework self-assessments, certification readiness |
| 05 Templates | Forms, registers, plans and reports to complete. Reporting examples: three papers and two briefings completed for the fictional operator |

CIRMP framework pathways shown on the standards map: ISO/IEC 27001, Essential Eight, NIST CSF 2.0, C2M2, AESCSF.

## Regulatory currency

Checked against the SOCI Act compilation C2026C00213 (C09), 4 June 2026 and the CIRMP Rules compilation F2026C00562 (C02), 10 June 2026. For existing in-scope assets, the first enhanced CIRMP obligations apply from 11 June 2027 and the rest from 11 June 2028 (CIRMP Rules r 4A(6)). The Citation Register lists the version of every source and, where recorded, the date it was accessed. Recheck any obligation against the current text before relying on it.

## Known limitations

| Limitation | What to do |
| --- | --- |
| Self-assessments derive most answers from control records and have not been validated by a framework owner or a third party. C2M2 results are indicative | Validate with each framework's own method |
| The Annex A Statement of Applicability lists risks for the first three mapped controls only | Accepted design limit |
| The Rules name AS ISO/IEC 27001:2023; Standards Australia publishes AS/NZS ISO/IEC 27001:2023 | Confirm with legal advice |
| The supplier security schedule has not been reviewed by a lawyer | Review before use |
| Workbook row checks are guardrails against common data-entry errors, not tamper-proof controls | A reviewer reads the authorising decision for every statutory filing (Operating Handbook) |
| At release v1.0 (December 2026) the kit has had no independent review by an ISO/IEC 27001 auditor, an OT and CIRMP practitioner or a lawyer | Treat paraphrases and self-assessment results as the kit's reading |
| ISO and IEC clauses are cited from published contents and public material and have not been checked against licensed copies | Check each clause you rely on against your own licensed copy |
| No operator has yet run the twelve-week adoption plan | Treat the timing as the kit's estimate |
| Everything describing the reference operator is synthetic | By design |

## Check the files

Run `python verify_kit.py` from the folder above the editions. It checks each edition's files against that edition's SHA256SUMS.txt, the release label in documents and workbooks, and the workbook provenance labels. Files outside the edition folders are not in the manifests.

## Sources and corrections

Sources as at 2 to 5 December 2026: the Citation Register (01 Method) gives the version and the date accessed for each. Where the kit differs from a source it cites, the source prevails. Send corrections to jon@jonluthje.com.

Licence: CC BY 4.0. See LICENSE and NOTICE.md.

© 2026 Jon Luthje · CC BY 4.0 · Independent work; not endorsed by any government or employer
