import json
import random
import re
from pathlib import Path


SEED = 20260730
TARGET_COUNT = 100


def paragraph_key(chunks):
    paragraph = "".join(chunk if isinstance(chunk, str) else chunk.get("text", "") for chunk in chunks)
    return re.sub(r"\W+", "", paragraph.lower())[:220]


def paragraph_text(chunks):
    return "".join(chunk if isinstance(chunk, str) else chunk.get("text", "") for chunk in chunks)


def load_keys(path):
    if not path.exists():
        return set()

    text = path.read_text(encoding="utf-8")
    keys = set()
    for match in re.finditer(r"chunks:\s*(\[.*?\]),\n\s*targets:", text, re.S):
        try:
            chunks = json.loads(match.group(1))
        except json.JSONDecodeError:
            continue
        keys.add(paragraph_key(chunks))
    return keys


def is_usable(paragraph):
    if re.search(r"\b(?:3[6-9]|4[0-9]|5[0-5])\s*\.\s*(?:What|Why|Which|How|According|One|The|We|Despite|Existing)", paragraph):
        return False
    if len(re.findall(r"\b(?:3[6-9]|4[0-9]|5[0-5])\s*\.", paragraph)) >= 2:
        return False
    if len(re.findall(r"\b[A-O]\)", paragraph)) >= 3:
        return False
    if len(re.findall(r"\b[6-8]\d\b", paragraph)) >= 3:
        return False
    if re.search(r"\b[5-8]\d\s*\.\s*A\)|\bA\).*?\bB\).*?\bC\).*?\bD\)", paragraph):
        return False
    if re.search(r"Here is a question", paragraph, re.I):
        return False
    if re.search(r"information given in one of the paragraphs|Identify the paragraph", paragraph, re.I):
        return False
    if re.search(r"\\u2022|•|Answer Sheet|Directions|Questions\s+\d+|Part\s+IV|/ \d{1,2}", paragraph, re.I):
        return False
    if re.search(r"[$&^]{2,}|[A-Za-z]\s{0,2}-\s{0,2}20\d{2}", paragraph):
        return False
    if re.search(r"__\d+__|\b\d{2,}(?:of|over)\b|\bS\d|(?:solid|direct)\s+\d{2}\b|\barc\b|\bpeopled\b", paragraph):
        return False
    if re.search(r"\b\d{2}\s+(?:evidence|but|and|with|for|to)\b", paragraph):
        return False
    if re.search(r"\b20\d{2}\s+\d{1,2}\s+[A-Za-z]|\b[A-M]\s+\d+\)", paragraph):
        return False
    if re.search(r"\b\d\s+\d\s+\d\b", paragraph):
        return False
    if re.search(r"\bmiddle\s+A\s+Stanford\b|\bdone a student\b", paragraph):
        return False
    if re.search(r"annoying bees|Conservation species and ecosystems vanish|from our memories and therefore", paragraph):
        return False
    return True


def sanitize_block(block):
    block = re.sub(r"\b20\d{2}\s+(?:6|06|12)\s+", "", block)
    block = re.sub(r'("text":\s*")\s*(?:\[[A-M]\]|[A-M]\))\s+', r"\1", block)
    block = re.sub(r'(")(?:\[[A-M]\]|[A-M]\))\s+', r"\1", block)
    block = re.sub(r"\b[A-P]\)(?=[A-Z])", "", block)
    block = re.sub(r"\b[A-M]\s+\d+\)\s*", "", block)
    block = re.sub(r"\b(\d+)\s*/\s*\d+\b", "", block)
    replacements = {
        "al down": "all down",
        "fe wer": "fewer",
        "infom ion": "information",
        "reli gi on": "religion",
        "i deas": "ideas",
        "i mages": "images",
        "wi th": "with",
        "o cle": "obstacle",
        "progn s": "programs",
        "projec .": "projects.",
        "scientis": "scientists",
        "scientiststs": "scientists",
        "enviromnental": "environmental",
        "fanning": "farming",
        "environmental cos": "environmental costs",
        "organic f: ms": "organic farms",
        "nobstaclear": "no clear",
        "United Stated": "United States",
        "the 7 actual": "the actual",
        "academia .But": "academia. But",
        "career trajectories .": "career trajectories.",
        "science- focused": "science-focused",
        "today 's": "today's",
        "Passage One There": "There",
        "modem life": "modern life",
        "nec essary": "necessary",
        "knowledge -based": "knowledge-based",
        "higher -level": "higher-level",
        "40of": "40% of",
        "70over": "70% over",
        "S50bn": "$50bn",
        "Self- sufficiency": "Self-sufficiency",
        "2050.yet": "2050. Yet",
        "C\\uff09First": "First",
        "N) Several": "Several",
        "0) One": "One",
    }
    for source, target in replacements.items():
        block = block.replace(source, target)
    return block


def extract_blocks(path):
    text = path.read_text(encoding="utf-8")
    blocks = re.findall(r"  \{\n    id: .*?\n  \},", text, re.S)
    extracted = []
    for block in blocks:
        block = sanitize_block(block)
        chunks_match = re.search(r"chunks:\s*(\[.*?\]),\n\s*targets:", block, re.S)
        if not chunks_match:
            continue
        try:
            chunks = json.loads(chunks_match.group(1))
        except json.JSONDecodeError:
            continue
        paragraph = paragraph_text(chunks)
        if not is_usable(paragraph):
            continue
        extracted.append((paragraph_key(chunks), block))
    return extracted


def renumber_block(block, index):
    block = re.sub(r'id: ".*?",', f'id: "cet6-reading-{index:03d}",', block, count=1)
    block = re.sub(r'level: ".*?",', f'level: "Passage {index}",', block, count=1)
    return block


def main():
    base_keys = load_keys(Path("app/passages-data.ts"))
    seen = set(base_keys)
    blocks = []
    skipped_existing = 0
    for path in sorted(Path("tmp").glob("cet6-*.ts")):
        for key, block in extract_blocks(path):
            if key in seen:
                if key in base_keys:
                    skipped_existing += 1
                continue
            seen.add(key)
            blocks.append(block)

    random.Random(SEED).shuffle(blocks)
    selected = blocks[:TARGET_COUNT]
    if len(selected) < TARGET_COUNT:
        print(f"Only {len(selected)} unique CET-6 candidates are available.")
    else:
        print(f"Selected {len(selected)} unique CET-6 candidates.")
    print(f"Skipped {skipped_existing} candidates already present in the base bank.")

    lines = [
        'import type { Passage } from "./passages-data";',
        "",
        "export const cet6Passages: Passage[] = [",
    ]
    for offset, block in enumerate(selected, start=101):
        lines.append(renumber_block(block, offset))
    lines.append("];")
    lines.append("")
    Path("app/passages-cet6-extra.ts").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
