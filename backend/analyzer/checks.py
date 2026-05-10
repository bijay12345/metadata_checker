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
                explanation="The document's modification date precedes its creation date, which is not possible under normal circumstances and may indicate metadata was altered.",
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
                title="Modified date and creation date are missing",
                severity=Severity.MEDIUM,
                confidence=0.6,
                explanation="""Both the dates are missing.""",
            )
        ]
    else:
        return []


def check_only_created_date_missing(meta) -> List[Finding]:
    created = meta.get("creationDate")

    if created is None:
        return [
            Finding(
                title="created date is missing",
                severity=Severity.MEDIUM,
                confidence=0.5,
                explanation="""Created dates is missing.""",
            )
        ]
    else:
        return []


def check_mod_date_gap_two_years(meta) -> List[Finding]:
    created = meta.get("creationDate")
    modified = meta.get("modDate")

    if created and modified:
        created_date = datetime.fromisoformat(created)
        modified_date = datetime.fromisoformat(modified)
        year_gap = abs((modified_date - created_date).days) / 365
        if year_gap >= 2:
            return [
                Finding(
                    title="Modification date gap exceeds two years",
                    severity=Severity.LOW,
                    confidence=0.4,
                    explanation="The gap between creation date and modification date is more than two years.",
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
                title="Date parsing error",
                severity=Severity.MEDIUM,
                confidence=0.7,
                explanation="Unable to parse the creation or modification date.",
            )
        ]

    return []


def check_creator_producer_mismatch(meta) -> List[Finding]:
    creator = meta.get("creator")
    producer = meta.get("producer")

    creator_text = (creator or "").lower()
    producer_text = (producer or "").lower()

    if creator_text is None or producer_text is None:
        return []

    if creator_text is not producer_text:
        return [
            Finding(
                title="Creator producer mismatch",
                severity=Severity.LOW,
                confidence=0.5,
                explanation="Creator and producer doesn't match.",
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
                title="Producer found in known online editor",
                severity=Severity.MEDIUM,
                confidence=0.65,
                explanation="Producer found in known online editor",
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
                title="acrobat or adobe",
                severity=Severity.LOW,
                confidence=0.4,
                explanation="Producer found as acrobat or adobe and creator found as non adobe",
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
                title="photo editing tool detected",
                severity=Severity.MEDIUM,
                confidence=0.6,
                explanation="This may indicate image-based editing or conversion, but could also occur when a scanned/image PDF was legitimately processed.",
            )
        ]
    else:
        return []


def check_author_missing(meta) -> List[Finding]:
    author = meta.get("author")

    if author is None:
        return [
            Finding(
                title="Author missing",
                severity=Severity.LOW,
                confidence=0.35,
                explanation="This indicates that the author is missing.",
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
                explanation="All important metadata fields in the document are empty or missing.",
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
                explanation="Title matches the file name",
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
