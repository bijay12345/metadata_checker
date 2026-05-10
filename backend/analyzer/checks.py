from analyzer.models import Finding, Severity
from typing import List
from datetime import datetime


def check_modified_before_created(meta) -> List[Finding]:
    created = meta.get("creationDate")
    modified = meta.get("modDate")

    if created is None or modified is None:
        return []

    if modified < created:
        return [
            Finding(
                title="Modified date is earlier than creation date",
                severity=Severity.HIGH,
                confidence=0.85,
                explanation="The PDF modification date is earlier than its creation date. This can happen when metadata is edited, incorrectly generated, or affected by a faulty document workflow.",
            )
        ]
    else:
        return []


def check_both_dates_missing(meta) -> List[Finding]:
    created = meta.get("creationDate")
    modified = meta.get("modDate")

    if created is None and modified is None:
        return [
            Finding(
                title="Creation and modification dates are missing",
                severity=Severity.MEDIUM,
                confidence=0.6,
                explanation="""Both PDF date fields are missing. This is common in scanned files or stripped metadata, but it can also mean the document was rebuilt or cleaned before sharing.""",
            )
        ]
    else:
        return []


def check_only_created_date_missing(meta) -> List[Finding]:
    created = meta.get("creationDate")

    if created is None:
        return [
            Finding(
                title="Creation date is missing",
                severity=Severity.MEDIUM,
                confidence=0.5,
                explanation="""The PDF has no creation date. This may be normal for some export tools, but it removes useful context for checking the document's history.""",
            )
        ]
    else:
        return []


def check_mod_date_gap_two_years(meta) -> List[Finding]:
    created = meta.get("creationDate")
    modified = meta.get("modDate")

    if created and modified:
        year_gap = abs((modified - created).days) / 365
        if year_gap >= 2:
            return [
                Finding(
                    title="Modification date gap exceeds two years",
                    severity=Severity.LOW,
                    confidence=0.4,
                    explanation="The document was modified more than two years after it was created. This can reflect a normal long-lived document, but it is worth reviewing with other metadata signals.",
                )
            ]
        return []
    else:
        return []


def check_date_parse_error(meta) -> List[Finding]:
    created = meta.get("creationDate")
    modified = meta.get("modDate")

    try:
        if created:
            datetime.fromisoformat(created)

        if modified:
            datetime.fromisoformat(modified)

    except Exception:
        return [
            Finding(
                title="Malformed metadata date",
                severity=Severity.MEDIUM,
                confidence=0.7,
                explanation="One of the PDF date fields could not be parsed. This may come from a non-standard PDF generator, a damaged file, or manually altered metadata.",
            )
        ]

    return []


def check_creator_producer_mismatch(meta) -> List[Finding]:
    creator = meta.get("creator")
    producer = meta.get("producer")

    creator_text = (creator or "").lower()
    producer_text = (producer or "").lower()

    if not creator_text or not producer_text:
        return []

    if creator_text != producer_text:
        return [
            Finding(
                title="Creator and producer do not match",
                severity=Severity.LOW,
                confidence=0.5,
                explanation="The software that created the document differs from the software that produced the final PDF. This is common in normal export workflows, but it may indicate later processing.",
            )
        ]
    else:
        return []


def check_known_online_editor(meta) -> List[Finding]:
    online_editors = [
        "smallpdf",
        "ilovepdf",
        "sejda",
        "pdfescape",
        "dochub",
    ]
    producer = meta.get("producer")
    producer_text = (producer or "").lower()

    if producer_text in online_editors:
        return [
            Finding(
                title="Known online PDF editor detected",
                severity=Severity.MEDIUM,
                confidence=0.65,
                explanation="The producer metadata matches a known online PDF editor. This may simply reflect compression, merging, or conversion, but it suggests the file was processed after creation.",
            )
        ]

    else:
        return []


def check_acrobat_producer_and_non_adobe_creator(meta) -> List[Finding]:
    creator = meta.get("creator")
    producer = meta.get("producer")

    creator_text = (creator or "").lower()
    producer_text = (producer or "").lower()

    if producer_text in ["acrobat", "adobe"] and creator_text != "adobe":
        return [
            Finding(
                title="Adobe producer with non-Adobe creator",
                severity=Severity.LOW,
                confidence=0.4,
                explanation="The PDF appears to have been produced by Adobe software after being created by another tool. This is a common legitimate workflow, such as exporting from Word and optimizing in Acrobat.",
            )
        ]
    else:
        return []


def check_photo_editing_tool_matched(meta) -> List[Finding]:
    creator = meta.get("creator")
    producer = meta.get("producer")

    creator_text = (creator or "").lower()
    producer_text = (producer or "").lower()
    photo_tools = [
        "photoshop",
        "gimp",
        "paint.net",
        "affinity photo",
    ]

    if producer_text in photo_tools or creator_text in photo_tools:
        return [
            Finding(
                title="Photo editing software detected",
                severity=Severity.MEDIUM,
                confidence=0.6,
                explanation="The metadata references photo editing software. This may indicate image-based editing or conversion, but it can also occur when a scanned or image-heavy PDF is legitimately processed.",
            )
        ]
    else:
        return []


def check_author_missing(meta) -> List[Finding]:
    author = meta.get("author")

    if author is None:
        return [
            Finding(
                title="Author field is missing",
                severity=Severity.LOW,
                confidence=0.35,
                explanation="The author field is empty. This is common and not suspicious by itself, but it reduces the amount of ownership context available in the metadata.",
            )
        ]
    else:
        return []


def check_all_meta_data_empty(meta) -> List[Finding]:
    meta_data = [
        "title",
        "author",
        "subject",
        "keywords",
        "creator",
        "producer",
        "creationDate",
        "modDate",
    ]

    all_empty = all(
        not meta.get(field) or str(meta.get(field)).strip() == "" for field in meta_data
    )

    if all_empty:
        return [
            Finding(
                title="All metadata fields are empty",
                severity=Severity.MEDIUM,
                confidence=0.6,
                explanation="Most descriptive metadata fields are empty. This can happen with scanner output or privacy cleanup, but it may also suggest the PDF metadata was stripped.",
            )
        ]

    return []


def check_title_match_filename(meta, filename) -> List[Finding]:
    title = meta.get("title")

    if title and title == filename:
        return [
            Finding(
                title="Title and filename match",
                severity=Severity.LOW,
                confidence=0.3,
                explanation="The document title exactly matches the filename. This is often auto-generated by export tools, but it provides little independent metadata context.",
            )
        ]

    return []


def run_all_checks(meta, filename):
    findings = []
    findings.extend(check_modified_before_created(meta))
    findings.extend(check_both_dates_missing(meta))
    findings.extend(check_only_created_date_missing(meta))
    findings.extend(check_mod_date_gap_two_years(meta))
    findings.extend(check_date_parse_error(meta))
    findings.extend(check_creator_producer_mismatch(meta))
    findings.extend(check_known_online_editor(meta))
    findings.extend(check_acrobat_producer_and_non_adobe_creator(meta))
    findings.extend(check_photo_editing_tool_matched(meta))
    findings.extend(check_author_missing(meta))
    findings.extend(check_all_meta_data_empty(meta))
    findings.extend(check_title_match_filename(meta, filename))

    return findings
