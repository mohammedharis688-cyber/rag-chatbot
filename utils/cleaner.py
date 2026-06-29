from collections import Counter
import re


# NORMALIZE HEADER / FOOTER TEXT


def normalize_line(line):

    line = line.strip()

    line = re.sub(
        r"\d+",
        "<NUM>",
        line
    )

    return line



# DETECT REPEATED HEADERS / FOOTERS


def detect_repeated_patterns(
    documents,
    position="top",
    lines_to_check=5,
    threshold=0.9
):

    candidates = []

    for doc in documents:

        lines = doc["content"].split("\n")

        if position == "top":
            selected = lines[:lines_to_check]
        else:
            selected = lines[-lines_to_check:]

        for line in selected:

            line = line.strip()

            if line:

                candidates.append(
                    normalize_line(line)
                )

    counter = Counter(
        candidates
    )

    min_frequency = int(
        len(documents) * threshold
    )

    patterns = set()

    for line, count in counter.items():

        if count >= min_frequency:

            patterns.add(
                line
            )

    return patterns



# REMOVE HEADERS / FOOTERS / EMPTY LINES


def clean_page_v6(
    document,
    headers,
    footers
):

    lines = document["content"].split("\n")

    cleaned = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        normalized = normalize_line(
            line
        )

        if normalized in headers:
            continue

        if normalized in footers:
            continue

        line = re.sub(
            r"\s+",
            " ",
            line
        )

        cleaned.append(
            line
        )

    return {
        "source": document["source"],
        "page": document["page"],
        "content": "\n".join(cleaned)
    }



# RECONSTRUCT TEXT PARAGRAPHS


def reconstruct_text(text):

    lines = text.split("\n")

    merged = []

    current = ""

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if current and current.endswith(
            (".", "!", "?", ":")
        ):

            merged.append(
                current
            )

            current = line

        else:

            if current:

                current += " " + line

            else:

                current = line

    if current:

        merged.append(
            current
        )

    return "\n\n".join(
        merged
    )