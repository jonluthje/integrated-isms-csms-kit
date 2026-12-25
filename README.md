# Integrated ISMS/CSMS kit for critical infrastructure

Frameworks are complicated. The questions aren't.

Many organisations run a separate system for every framework they answer to: enterprise risk, the regulator's framework, ISO 27001, the OT security programme. There's nothing wrong with any of them, but they're run independently, on different input criteria, and someone has to reconcile them. This kit shows how to integrate them.

It's an open toolkit for running information security and OT cyber security in critical infrastructure as one system: ISO/IEC 27001 as the management system across IT and OT, ISO 22301 for resilience, IEC 62443 for the OT security programme, and the CIRMP framework pathways as lenses on one control catalogue and one evidence model.

## Seven questions

The questions work for any organisation. Ask them one critical service at a time. The worked examples answer them for critical infrastructure operators:

1. What must we comply with?
2. What do we have that matters?
3. What could go wrong?
4. Who decides what risk we'll accept?
5. What are we doing about it?
6. How do we know it's working?
7. Who needs to know, and why?

Each edition's START_HERE.md shows where the kit answers each one, and the worked workbook's Start sheet answers all seven for the synthetic reference operator, with the record behind every answer. The design rule underneath: one management system, many lenses, one evidence model.

## What makes it different

- **Worked, not blank.** Each edition pairs a blank master workbook with a worked workbook, documents and examples completed for a synthetic reference operator, so you can see the judgement calls, not just the boxes.
- **Every requirement traces to its source.** Each edition's Citation Register (01 Method) lists every requirement row with its sources. Audit it line by line, or argue with it line by line.
- **IT and OT in one system.** One control catalogue, one evidence model and one risk method, which draws on ISO 31000 as well as ISO/IEC 27005 so cyber risk can sit beside the rest of the business's risks.
- **Criticality you can defend.** Service criticality is a business impact analysis to ISO 22301. Entity criticality is recorded as the AEMO tool reports it in the energy editions (E-CAT or G-CAT) and as the SOCI Act s 5 classification in the water edition. The kit never scores you.
- **A workbook that checks itself.** Live checks flag, for example, a closure without an effectiveness check, a report approved with returns outstanding, or a High risk with no acceptance.

## How I made it

I designed the system and the prompts. AI did the drafting.

A second AI model then tried to break it. It checked the facts against the legislation, opened the workbooks, and tried to do each role's job using only the kit. Every finding was checked against the sources, fixed and sent back. That took 27 release candidates.

The method works for anything like this: one model drafts, another attacks, someone who knows the subject decides, and every requirement needs a source.

## Who this is for

Anyone who has to answer the seven questions and wants the answers in one place.

- **Critical infrastructure operators, and the people who advise or audit them.** The four editions are written for you: electricity generation, electricity transmission, gas transmission and bulk water. The Commonwealth and Queensland obligations are already in them. Outside Queensland, replace the state layer.
- **Other organisations that run industrial systems,** such as manufacturing or mining. The method, controls, workbook and templates carry over. Start from the closest edition and swap in your own obligations.
- **Everyone else.** The questions, the risk method and the information security side carry over too. Swap in your own obligations and leave out the OT parts.

You'll need someone to run it, a sponsor in top management and access to legal advice, plus an OT security lead if you run OT. If you're a small team, start with the seven questions and the worked example, not the whole kit.

## Status and limits

- Not legal, regulatory or audit advice. Confirm every obligation for your own assets with the source and your advisers.
- Release v1.0 has had no independent review by an ISO/IEC 27001 auditor, an OT and CIRMP practitioner or a lawyer.
- No operator has run the twelve-week adoption plan. The timing is an estimate.
- ISO and IEC clauses are cited from published contents and public material, and haven't been checked against licensed copies.

Each edition's `RELEASE_NOTES.md` lists the known limitations in full.

## Editions

| Folder | For | CIRMP pathway frameworks shown |
| --- | --- | --- |
| Kit_generation | Electricity generation | ISO/IEC 27001, Essential Eight, NIST CSF 2.0, C2M2, AESCSF |
| Kit_transmission | Electricity transmission | ISO/IEC 27001, Essential Eight, NIST CSF 2.0, C2M2, AESCSF |
| Kit_water | Bulk water supply and treatment, with a referable dam | ISO/IEC 27001, Essential Eight, NIST CSF 2.0, C2M2 |
| Kit_gas | Gas transmission | ISO/IEC 27001, Essential Eight, NIST CSF 2.0, C2M2, AESCSF |

## Start here

1. Open your edition's `START_HERE.md`.
2. Read the two-page executive overview: `00 Start here/01_Executive_Overview.pdf`. It follows one decision for a fictional operator from the service to the record that authorises it.
3. Look at the one-page standards map: `01 Method/Standards_Map_<edition>.pdf`.
4. Read the primer: `03 Operating documents/ISMS_CSMS_Primer_v1.6.docx`.
5. Open the worked workbook in `02 Workbook` to see a completed set of records, then the blank master workbook to start your own.
6. See the same case written up for a board, a CIO and an executive review: `05 Templates/Reporting examples`.

File names carry the content edition (v1.6); the release is v1.0.

## Check the files

```
python verify_kit.py
```

It checks each edition's files against that edition's SHA256SUMS.txt, the release label in documents and workbooks, and the workbook provenance labels. Files outside the edition folders are not in the manifests. Python 3.10 or later; no other packages.

## Currency

Regulatory content is checked against the SOCI Act compilation C09 (4 June 2026) and the CIRMP Rules compilation C02 (10 June 2026). The Citation Register in each edition lists the version of every source and, where recorded, the date it was accessed. Confirm every obligation for your own assets against the current text.

## Contributing

Issues are welcome, and corrections can also be sent to jon@jonluthje.com. Please give the source for any correction: the instrument, clause or page. Roles, not names, and nothing confidential.

## Licence and citation

CC BY 4.0 for the kit's own material. NOTICE.md lists each third-party source, its owner and terms. To cite the kit, use CITATION.cff or the DOI: [10.5281/zenodo.25643153](https://doi.org/10.5281/zenodo.25643153).

https://github.com/jonluthje/integrated-isms-csms-kit

Independent work in a private capacity. Not endorsed by any government, employer or operator.
