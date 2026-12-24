"""Verify the integrated ISMS/CSMS kit release using Python 3.10 or later. Run from the folder that holds the Kit_<edition> folders."""
# © 2026 Jon Luthje · CC BY 4.0 · Independent work; not endorsed by any government or employer
from __future__ import annotations

import csv
import hashlib
import io
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from zipfile import ZipFile


BUILD = "v1.0"
SCHEMA = "1.11"
SYNTHETIC = "Synthetic example"
KIT_REFERENCE = "Kit reference"
SECTORS = ("generation", "transmission", "water", "gas")
VIEWS = (
    "Services", "Obligations and Controls", "Statement of Applicability", "Annex A SoA",
    "Framework Scores", "Strategic Risks", "Control Implementations", "Operational Resilience",
    "Supplier Assurance", "Treatments and Decisions", "Evidence and Assurance",
    "Objectives and Performance", "Applicability Review", "Timing References",
)
REFERENCES = {"D03_REG", "D03_OBL", "D03_TIM", "Obligations and Controls", "Timing References"}
REL_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
AUTHOR = "Jon Luthje"
MARK = "© 2026 Jon Luthje · CC BY 4.0 · Independent work; not endorsed by any government or employer"
RELEASE_DATE = "2026-12-06"
TOOL_DEFAULTS = ("un-named", "pptxgenjs", "openpyxl", "python-docx")
REPORTING = (
    "Example_Board_and_ARC_Decision_Brief_v1.6.docx", "Example_CIO_Investment_Brief_v1.6.docx",
    "Example_Executive_Management_Review_v1.6.docx", "Example_Board_and_ARC_Briefing_v1.6.pptx", "Example_CIO_Briefing_v1.6.pptx",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def parts(archive: ZipFile, name: str) -> ET.Element:
    return ET.fromstring(archive.read(name))


def relationships(archive: ZipFile, name: str) -> dict[str, str]:
    directory, filename = posixpath.split(name)
    links = posixpath.join(directory, "_rels", filename + ".rels")
    if links not in archive.namelist():
        return {}
    targets = {}
    for rel in parts(archive, links):
        if rel.get("TargetMode") == "External":
            continue
        target = rel.attrib["Target"]
        targets[rel.attrib["Id"]] = (
            target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join(directory, target))
        )
    return targets


def worksheets(archive: ZipFile) -> dict[str, str]:
    workbook = "xl/workbook.xml"
    targets = relationships(archive, workbook)
    return {sheet.attrib["name"]: targets[sheet.attrib[REL_ID]]
            for sheet in parts(archive, workbook).findall("./{*}sheets/{*}sheet")}


def column(address: str) -> str:
    return address.rstrip("0123456789")


def column_number(address: str) -> int:
    number = 0
    for char in column(address):
        number = number * 26 + ord(char) - 64
    return number


def row_values(row: ET.Element) -> dict[str, str]:
    cells = {}
    for cell in row.findall("{*}c"):
        inline = cell.find("{*}is")
        cells[column(cell.attrib["r"])] = (
            "".join(node.text or "" for node in inline.iterfind(".//{*}t"))
            if inline is not None else cell.findtext("{*}v", default="")
        )
    return cells


def check_manifest(folder: Path, build: str = BUILD) -> int:
    lines = (folder / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    require(bool(lines) and lines[0] == f"# Release {build}", f"{folder.name}: wrong manifest build")
    listed = {}
    require(len(lines) > 1 and lines[1] == f"# {MARK}", f"{folder.name}: manifest lacks the attribution line")
    for line in lines[2:]:
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        require(match is not None, f"{folder.name}: malformed manifest entry")
        digest, name = match.groups()
        require(name not in listed, f"{folder.name}: duplicate manifest entry {name}")
        listed[name] = digest
    files = {file.relative_to(folder).as_posix(): file for file in folder.rglob("*")
             if file.is_file() and file != folder / "SHA256SUMS.txt"}
    require(files.keys() == listed.keys(), f"{folder.name}: manifest entries and files differ")
    for name, file in files.items():
        require(hashlib.sha256(file.read_bytes()).hexdigest() == listed[name],
                f"{folder.name}: checksum differs for {name}")
    return len(files)


def check_footers(folder: Path, build: str = BUILD) -> None:
    for file in folder.rglob("*.docx"):
        with ZipFile(file) as archive:
            notices = [
                "".join(node.text or "" for node in parts(archive, name).iterfind(".//{*}t"))
                for name in archive.namelist() if re.fullmatch(r"word/footer\d+\.xml", name)
            ]
            require(bool(notices) and all(build in notice for notice in notices),
                    f"{file.relative_to(folder.parent)}: footer lacks the release label")


def check_links(folder: Path) -> None:
    """Every file START_HERE.md links to is in the edition."""
    text = (folder / "START_HERE.md").read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)#]+)\)", text):
        if re.match(r"[a-z]+://", target):
            continue
        require((folder / unquote(target)).is_file(), f"{folder.name}: START_HERE.md links to a missing file, {unquote(target)}")


def pdf_text(data: bytes) -> bytes:
    """The PDF's bytes plus every Flate stream decompressed, so properties inside object streams are seen too."""
    import zlib
    chunks = [data]
    for match in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.S):
        try:
            chunks.append(zlib.decompress(match.group(1)))
        except zlib.error:
            pass
    return b"\n".join(chunks)


def check_metadata(folder: Path) -> int:
    """Document properties carry the author, the title and the release date, and nothing a generating tool adds.
    Core properties: only title, description (the attribution line), creator, lastModifiedBy, created and modified; a title in every file;
    the author in both author fields; both dates the release date at midnight. app.xml: empty in documents and
    workbooks; in decks only the format and slide and notes counts, matching the deck. Custom properties: none.
    PDFs: Info with Title, Author, Subject (the attribution line) and the release date only; no Producer, Creator or tool name anywhere."""
    checked = 0
    stamp = f"{RELEASE_DATE}T00:00:00Z"
    core_allowed = {"coreProperties", "title", "description", "creator", "lastModifiedBy", "created", "modified"}
    for file in sorted(f for f in folder.rglob("*") if f.suffix in (".docx", ".pptx", ".xlsx", ".pdf")):
        name = file.relative_to(folder.parent).as_posix()
        if file.suffix == ".pdf":
            text = pdf_text(file.read_bytes())
            require(b"/Producer" not in text and b"/Creator" not in text, f"{name}: PDF names its producer or creator")
            require(not any(t.encode() in text.lower() for t in TOOL_DEFAULTS + ("cairo", "pypdf", "qpdf", "reportlab", "libreoffice")),
                    f"{name}: PDF holds a tool name")
            require(f"/Author ({AUTHOR})".encode() in text, f"{name}: PDF author is not {AUTHOR!r}")
            require(f"/Subject ({MARK})".encode("latin-1") in text, f"{name}: PDF subject is not the attribution line")
            dates = [re.sub(rb"\\([0-7]{3})", lambda m: bytes([int(m.group(1), 8)]), d)
                     for d in re.findall(rb"/(?:CreationDate|ModDate) \(([^)]*)\)", text)]
            require(dates == [f"D:{RELEASE_DATE.replace('-', '')}".encode()], f"{name}: PDF dates are {dates}")
            checked += 1
            continue
        with ZipFile(file) as archive:
            names = archive.namelist()
            props = [n for n in names if n.startswith("docProps/") and n.endswith(".xml")]
            require("docProps/core.xml" in props, f"{name}: no core properties")
            for part in props:
                root = parts(archive, part)
                tags = {node.tag.rsplit("}", 1)[-1] for node in root.iter()}
                for node in root.iter():
                    require(not any(t in (node.text or "").casefold() for t in TOOL_DEFAULTS),
                            f"{name}: {part} holds a tool default")
                if part == "docProps/core.xml":
                    require(tags <= core_allowed, f"{name}: core properties include {sorted(tags - core_allowed)}")
                    require(bool((root.findtext("{*}title") or "").strip()), f"{name}: no title")
                    require(root.findtext("{*}description") == MARK, f"{name}: Comments property is not the attribution line")
                    for field in ("creator", "lastModifiedBy"):
                        value = root.findtext(f"{{*}}{field}", default="")
                        require(value == AUTHOR, f"{name}: {field} is {value!r}, not {AUTHOR!r}")
                    for field in ("created", "modified"):
                        value = root.findtext(f"{{*}}{field}", default="")
                        require(value == stamp, f"{name}: {field} is {value!r}, not {stamp!r}")
                elif part == "docProps/app.xml":
                    if file.suffix == ".pptx":
                        require(tags <= {"Properties", "PresentationFormat", "Slides", "Notes"},
                                f"{name}: app properties include {sorted(tags - {'Properties', 'PresentationFormat', 'Slides', 'Notes'})}")
                        slides = sum(1 for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
                        notes = sum(1 for n in names if re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", n))
                        require(root.findtext("{*}Slides") in (None, str(slides)), f"{name}: Slides count is not {slides}")
                        require(root.findtext("{*}Notes") in (None, str(notes)), f"{name}: Notes count is not {notes}")
                    else:
                        require(len(root) == 0, f"{name}: app properties are set")
                elif part == "docProps/custom.xml":
                    require(len(root) == 0, f"{name}: custom properties are set")
                else:
                    raise ValueError(f"{name}: unexpected property part {part}")
        checked += 1
    return checked


def check_provenance(archive: ZipFile, path: str, name: str, worked: bool) -> int:
    sheet = parts(archive, path)
    rows = sheet.findall("./{*}sheetData/{*}row")
    headers = row_values(rows[0])
    provenance = next((col for col, val in headers.items() if val.casefold() == "provenance"), "")
    require(bool(provenance), f"{name}: missing provenance field")
    number = column_number(provenance)
    require(not any(int(c.attrib["min"]) <= number <= int(c.attrib["max"]) and c.get("hidden") in ("1", "true")
                    for c in sheet.findall("./{*}cols/{*}col")), f"{name}: provenance column is hidden")
    for table_path in relationships(archive, path).values():
        if not table_path.startswith("xl/tables/"):
            continue
        table = parts(archive, table_path)
        last_column = column(table.attrib["ref"].split(":")[-1])
        fields = table.findall("./{*}tableColumns/{*}tableColumn")
        require(last_column == provenance and fields[-1].attrib["name"].casefold() == "provenance",
                f"{name}: table excludes provenance")

    reference_sheet = name in REFERENCES
    print_label = KIT_REFERENCE if reference_sheet else SYNTHETIC
    if worked:
        footer = sheet.findtext("./{*}headerFooter/{*}oddFooter", default="")
        require(print_label in footer and BUILD in footer, f"{name}: print footer lacks provenance or build")
    output = io.StringIO(newline="")
    if name in VIEWS:
        writer = csv.writer(output)
        writer.writerow(("Record", "Provenance"))
    records = 0
    for row in rows[1:]:
        values = row_values(row)
        record = values.get("A", "")
        label = values.get(provenance, "")
        if not worked or not record:
            require(not label, f"{name}!{provenance}{row.attrib['r']}: unexpected provenance")
            continue
        expected = KIT_REFERENCE if reference_sheet or (name == "D03_RegLinks" and record == "CTL_PROFILE") else SYNTHETIC
        require(label == expected, f"{name}!{provenance}{row.attrib['r']}: expected {expected}")
        if name in VIEWS:
            writer.writerow((record, label))
        records += 1
    if name in VIEWS:
        output.seek(0)
        exported = list(csv.DictReader(output))
        require(len(exported) == records and all(row["Provenance"] == print_label for row in exported),
                f"{name}: exported records lack provenance")
    return records


def check_workbook(file: Path) -> int:
    worked = "Worked_Example" in file.name
    with ZipFile(file) as archive:
        sheets = worksheets(archive)
        report = parts(archive, sheets["Report"]).findall("./{*}sheetData/{*}row")
        report_values = {int(row.attrib["r"]): row_values(row) for row in report}
        require(report_values[2].get("B") == BUILD and report_values[3].get("B") == SCHEMA,
                f"{file.name}: release label or schema mismatch")
        schema_rows = parts(archive, sheets["Schema"]).findall("./{*}sheetData/{*}row")
        registry = {values["A"]: values for row in schema_rows if (values := row_values(row)).get("A") in sheets}
        required = set(VIEWS) | {"D03_RegLinks"}
        required.update(name for name, values in registry.items() if values.get("B") in ("Variant", "Overlay"))
        require(set(sheets) <= registry.keys() | {"Schema"}, f"{file.name}: incomplete sheet index")
        record_count = 0
        for name in sorted(required):
            require(registry[name].get("F") == SCHEMA and "provenance" in registry[name].get("D", "").lower(),
                    f"{file.name}: {name} missing provenance in schema")
            record_count += check_provenance(archive, sheets[name], name, worked)
        return record_count


def main() -> None:
    root = Path(__file__).resolve().parent
    # Collateral (posts, emails, talk material) never ships: fail if any of it is in the bundle
    stray = [p.relative_to(root).as_posix() for p in root.rglob("*") if "collateral" in p.relative_to(root).as_posix().lower()]
    require(not stray, f"Collateral content found in the bundle: {stray[:5]}")
    totals = {"files": 0, "workbooks": 0, "records": 0}
    for sector in SECTORS:
        kit = root / f"Kit_{sector}"
        if not kit.is_dir():
            continue
        totals["files"] += check_manifest(kit)
        check_footers(kit)
        check_metadata(kit)
        for name in ("LICENSE", "NOTICE.md", "START_HERE.md", "00 Start here/01_Executive_Overview.pdf",
                     "02 Workbook/ISMS_CSMS_Master_Workbook_v1.6.xlsx", *(f"05 Templates/Reporting examples/{n}" for n in REPORTING)):
            require((kit / name).is_file(), f"{kit.name}: {name} missing")
        require(len(list((kit / "02 Workbook").glob("ISMS_CSMS_Worked_Example_*_v1.6.xlsx"))) == 1, f"{kit.name}: worked example workbook missing")
        check_links(kit)
        release = (kit / "RELEASE_NOTES.md").read_text(encoding="utf-8")
        require(release.startswith(f"# Release {BUILD}") and f"Workbook schema {SCHEMA}." in release,
                f"{kit.name}: release notes do not identify the current build")
        for file in sorted((kit / "02 Workbook").glob("*.xlsx")):
            totals["records"] += check_workbook(file)
            totals["workbooks"] += 1
    require(totals["workbooks"] > 0, "no Kit_<edition> folder found next to this script")
    print(f"{BUILD}: {totals['files']} files, {totals['workbooks']} workbooks and "
          f"{totals['records']} provenance-labelled records and view rows verified.")



if __name__ == "__main__":
    main()
