from datetime import datetime


def clean_value(value):
    if value is None:
        return None
    value = value.strip()
    if value == "":
        return None

    return value


def parse_pdf_date(value):
    raw_string = clean_value(value)
    if raw_string is None:
        return None

    if raw_string.startswith("D:"):
        raw_string = raw_string[2:]

    try:
        data_parsed = raw_string[:14]
        return datetime.strptime(data_parsed, "%Y%m%d%H%M%S")
    except ValueError:
        return None


def extract_cleaned_value(meta_data):
    try:
        return {
            "format": clean_value(meta_data.get("format")),
            "title": clean_value(meta_data.get("title")),
            "author": clean_value(meta_data.get("author")),
            "subject": clean_value(meta_data.get("subject")),
            "keywords": clean_value(meta_data.get("keywords")),
            "creator": clean_value(meta_data.get("creator")),
            "producer": clean_value(meta_data.get("producer")),
            "creationDate": parse_pdf_date(meta_data.get("creationDate")),
            "modDate": parse_pdf_date(meta_data.get("modDate")),
            "encryption": clean_value(meta_data.get("encryption")),
        }
    except Exception as e:
        print(e)
        return {}
