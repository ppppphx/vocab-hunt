import json
import random
import re
from dataclasses import dataclass
from pathlib import Path


SEED = 20260731
PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORDNET_DIR = PROJECT_ROOT / "node_modules" / "wordnet-db" / "dict"
WORD_PATTERN = re.compile(r"(?<![A-Za-z])([A-Za-z]+(?:-[A-Za-z]+)?(?:'[A-Za-z]+)?)(?![A-Za-z])")


COMMON_WORDS = {
    "about",
    "above",
    "across",
    "after",
    "again",
    "against",
    "almost",
    "along",
    "already",
    "also",
    "although",
    "always",
    "among",
    "another",
    "around",
    "because",
    "become",
    "before",
    "being",
    "believe",
    "better",
    "between",
    "business",
    "children",
    "college",
    "company",
    "country",
    "course",
    "different",
    "during",
    "early",
    "either",
    "enough",
    "especially",
    "every",
    "everything",
    "family",
    "father",
    "first",
    "following",
    "found",
    "friend",
    "future",
    "general",
    "getting",
    "given",
    "going",
    "government",
    "great",
    "group",
    "having",
    "however",
    "human",
    "important",
    "large",
    "later",
    "little",
    "living",
    "longer",
    "making",
    "money",
    "mother",
    "number",
    "often",
    "other",
    "people",
    "person",
    "place",
    "problem",
    "public",
    "rather",
    "really",
    "right",
    "school",
    "second",
    "several",
    "small",
    "something",
    "state",
    "still",
    "student",
    "system",
    "their",
    "there",
    "these",
    "thing",
    "think",
    "those",
    "though",
    "through",
    "today",
    "under",
    "until",
    "using",
    "where",
    "which",
    "while",
    "without",
    "woman",
    "women",
    "world",
    "would",
    "year",
    "young",
}


EASY_ACADEMIC_WORDS = {
    "ability",
    "access",
    "achieve",
    "activity",
    "adult",
    "affect",
    "amount",
    "argument",
    "available",
    "beneficial",
    "career",
    "challenge",
    "claim",
    "climate",
    "colleague",
    "communication",
    "community",
    "complex",
    "concern",
    "continue",
    "conventional",
    "create",
    "creative",
    "culture",
    "current",
    "decade",
    "decline",
    "demand",
    "depend",
    "despite",
    "development",
    "disease",
    "economic",
    "education",
    "effective",
    "effort",
    "employer",
    "equality",
    "evidence",
    "experience",
    "factor",
    "financial",
    "gender",
    "generation",
    "growth",
    "impact",
    "increase",
    "individual",
    "influence",
    "information",
    "international",
    "issue",
    "majority",
    "management",
    "method",
    "opportunity",
    "organization",
    "overall",
    "policy",
    "positive",
    "potential",
    "previous",
    "privacy",
    "process",
    "protect",
    "provide",
    "reduce",
    "region",
    "remain",
    "report",
    "research",
    "resource",
    "risk",
    "setting",
    "significant",
    "skill",
    "social",
    "strategy",
    "study",
    "suggest",
    "support",
    "technology",
    "threat",
    "traditional",
    "trend",
    "usage",
}


BASIC_SKIP_WORDS = {
    "acceptable",
    "according",
    "academic",
    "animal",
    "animals",
    "appropriate",
    "average",
    "attention",
    "century",
    "change",
    "classroom",
    "communicate",
    "communication",
    "community",
    "compare",
    "compared",
    "complete",
    "comfortable",
    "connection",
    "degree",
    "determine",
    "develop",
    "developing",
    "development",
    "direction",
    "difference",
    "different",
    "difficult",
    "digital",
    "education",
    "educational",
    "employee",
    "environment",
    "environmental",
    "example",
    "experience",
    "finding",
    "findings",
    "general",
    "generally",
    "generation",
    "gender",
    "global",
    "greater",
    "hundred",
    "improve",
    "improved",
    "include",
    "including",
    "increase",
    "increasingly",
    "interested",
    "knowledge",
    "learn",
    "learning",
    "negative",
    "need",
    "needed",
    "opportunity",
    "organization",
    "particular",
    "particularly",
    "population",
    "position",
    "possible",
    "primary",
    "percent",
    "produce",
    "production",
    "productive",
    "provide",
    "providing",
    "proper",
    "qualified",
    "quarter",
    "regardless",
    "relationship",
    "relatively",
    "report",
    "reported",
    "researcher",
    "science",
    "scientist",
    "situation",
    "sleep",
    "sleeping",
    "subsequent",
    "successful",
    "serious",
    "teacher",
    "teachers",
    "technical",
    "technology",
    "ticket",
    "traditional",
    "understand",
    "understanding",
    "update",
    "watch",
    "watching",
    "workplace",
    "young",
    "younger",
}


PROPER_OR_CONTEXT_WORDS = {
    "africa",
    "african",
    "america",
    "american",
    "asia",
    "asian",
    "australia",
    "britain",
    "british",
    "california",
    "canada",
    "canadian",
    "china",
    "chinese",
    "delaware",
    "english",
    "europe",
    "european",
    "facebook",
    "finland",
    "france",
    "german",
    "germany",
    "guardian",
    "harvard",
    "instagram",
    "israel",
    "japan",
    "latin",
    "london",
    "mexico",
    "michaels",
    "nebraska",
    "oregon",
    "proposition",
    "rockefeller",
    "snapchat",
    "stanford",
    "target",
    "tennessee",
    "toronto",
    "twitter",
    "utah",
    "washington",
    "wordnet",
}


OCR_SUSPECTS = {
    "don",
    "don5t",
    "doesn",
    "isn",
    "aren",
    "weren",
    "didn",
    "can",
    "couldn",
    "shouldn",
    "wouldn",
}


SURFACE_FIRST_WORDS = {
    "advanced",
    "misguided",
}


BRITISH_VARIANTS = {
    "behaviour": "behavior",
    "behaviours": "behavior",
    "centre": "center",
    "centres": "center",
    "colour": "color",
    "colours": "color",
    "favour": "favor",
    "favours": "favor",
    "favourite": "favorite",
    "favourites": "favorite",
    "labour": "labor",
    "neighbour": "neighbor",
    "neighbours": "neighbor",
    "organisation": "organization",
    "organisations": "organization",
    "organise": "organize",
    "organised": "organize",
    "organising": "organize",
    "programme": "program",
    "programmes": "program",
    "realise": "realize",
    "realised": "realize",
    "realising": "realize",
    "recognise": "recognize",
    "recognised": "recognize",
    "recognising": "recognize",
    "standardisation": "standardization",
}


POS_PREFERENCE_BY_SUFFIX = [
    (("ly",), ["r", "a", "n", "v"]),
    (("ed", "ing"), ["v", "a", "n", "r"]),
    (("ous", "ive", "able", "ible", "al", "ial", "ic", "ary", "less"), ["a", "n", "v", "r"]),
    (("tion", "sion", "ment", "ness", "ity", "ance", "ence", "ship", "ism"), ["n", "a", "v", "r"]),
]


@dataclass(frozen=True)
class WordnetEntry:
    pos: str
    definition: str


@dataclass
class Candidate:
    start: int
    end: int
    word: str
    lemma: str
    definition: str
    sentence: str
    sentence_index: int
    score: float
    local_rank: int = 0


def compact_spaces(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def clean_visible_paragraph(value: str) -> str:
    """Remove OCR/layout artifacts from CET reading passages before targeting."""
    cleaned = compact_spaces(value)

    # Drop short section headings that were glued before paragraph markers,
    # e.g. 'Green Revolution vs Environmentalists 4 [N] Borlaug...'.
    cleaned = re.sub(
        r'(^|[.!?]["\']?\s+)'
        r'[A-Z][A-Za-z0-9&,\-\' ]{1,80}?\s+'
        r'(?:\d+\s*)?\[[A-Z]\]\s+',
        r"\1",
        cleaned,
    )

    # Drop heading fragments after markers, e.g. '[J] Land Usage: Over...'.
    cleaned = re.sub(
        r'\s+(?:\d+\s*)?\[[A-Z]\]\s+'
        r'[A-Z][A-Za-z0-9&,\-\' ]{1,45}:\s+',
        " ",
        cleaned,
    )

    cleaned = re.sub(r"\s+(?:\d+\s*)?\[[A-Z]\]\s+", " ", cleaned)
    cleaned = re.sub(r"^(?:\d+\s*)?\[[A-Z]\]\s+", "", cleaned)
    cleaned = re.sub(r"\s+\d+\s+[A-Z]\)\s+", " ", cleaned)
    cleaned = re.sub(r"(^|\s+)[A-Z0]\)\s+", r"\1", cleaned)

    question_tail = re.search(
        r"\s+\d{1,3}\.\s*"
        r"(?:What|Why|How|Which|Who|Where|When|According|From)\b",
        cleaned,
    )
    if question_tail:
        cleaned = cleaned[: question_tail.start()]

    cleaned = re.sub(
        r"\s+\d+\.\s+[A-Z][A-Za-z&,\-\' ]{1,45}\s+(?=[A-Z][a-z])",
        " ",
        cleaned,
    )
    cleaned = re.sub(r"\s+\d+\s*[.·]\s*20\d{2}\s+\d+\s*[.·]\s*", " ", cleaned)
    cleaned = re.sub(r"\s+\d+(?:\s+\d+){1,}\s+by\s*$", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\s+\d+\s+by\s*$", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\s+\d+(?:\s+\d+){1,}\s*$", "", cleaned)
    cleaned = re.sub(r"(?<=[.!?])(?=[A-Z])", " ", cleaned)
    cleaned = re.sub(r"(?<=[A-Za-z]),(?=[A-Za-z])", ", ", cleaned)
    cleaned = re.sub(r"(?<=%)of\b", " of", cleaned)
    cleaned = re.sub(r"(?<=[A-Za-z])-\s+(?=[A-Za-z])", "-", cleaned)
    cleaned = re.sub(r"\bYours chances\b", "Your chances", cleaned)
    cleaned = re.sub(r"\s+([,.;:!?])", r"\1", cleaned)
    cleaned = re.sub(r"(?<=[A-Za-z]),(?=[A-Za-z])", ", ", cleaned)
    cleaned = re.sub(r"\(\s+", "(", cleaned)
    cleaned = re.sub(r"\s+\)", ")", cleaned)
    return compact_spaces(cleaned)


def load_data_file(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not line or not line[0].isdigit():
            continue
        if " | " not in line:
            continue
        left, gloss = line.split(" | ", 1)
        parts = left.split()
        if not parts or len(parts[0]) != 8:
            continue
        definition = gloss.split(";", 1)[0].strip().strip('"')
        if definition:
            data[parts[0]] = definition
    return data


def load_wordnet() -> dict[str, list[WordnetEntry]]:
    files = {
        "n": ("index.noun", "data.noun"),
        "v": ("index.verb", "data.verb"),
        "a": ("index.adj", "data.adj"),
        "r": ("index.adv", "data.adv"),
    }
    by_lemma: dict[str, list[WordnetEntry]] = {}

    for pos, (index_name, data_name) in files.items():
        definitions = load_data_file(WORDNET_DIR / data_name)
        for line in (WORDNET_DIR / index_name).read_text(encoding="utf-8", errors="ignore").splitlines():
            if not line or line.startswith(" ") or line.startswith("\t"):
                continue
            parts = line.split()
            if len(parts) < 6 or not parts[2].isdigit() or not parts[3].isdigit():
                continue
            lemma = parts[0].lower()
            if "_" in lemma:
                continue
            synset_count = int(parts[2])
            pointer_count = int(parts[3])
            offset_start = 6 + pointer_count
            offsets = parts[offset_start : offset_start + synset_count]
            entries = [
                WordnetEntry(pos=pos, definition=definitions[offset])
                for offset in offsets
                if offset in definitions
            ]
            if entries:
                by_lemma.setdefault(lemma, []).extend(entries)

    return by_lemma


def sentence_spans(paragraph: str) -> list[tuple[int, int, str]]:
    spans = []
    start = 0
    for match in re.finditer(r"(?<=[.!?])\s+(?=[\"']?[A-Z])", paragraph):
        end = match.start()
        if end > start:
            spans.append((start, end, paragraph[start:end].strip()))
        start = match.end()
    if start < len(paragraph):
        spans.append((start, len(paragraph), paragraph[start:].strip()))
    return [(left, right, text) for left, right, text in spans if len(WORD_PATTERN.findall(text)) >= 3]


def lemma_candidates(word: str) -> list[str]:
    lower = word.lower().strip("'")
    if lower.endswith("'s"):
        lower = lower[:-2]
    if "-" in lower or "'" in lower:
        return []

    variants = []
    if lower in BRITISH_VARIANTS:
        variants.append(BRITISH_VARIANTS[lower])
    if lower.endswith("ies") and len(lower) > 4:
        variants.append(lower[:-3] + "y")
    if lower.endswith("ied") and len(lower) > 4:
        variants.append(lower[:-3] + "y")
    if lower.endswith("ing") and len(lower) > 6:
        stem = lower[:-3]
        variants.extend([stem, stem + "e"])
        if len(stem) > 2 and stem[-1] == stem[-2]:
            variants.append(stem[:-1])
    if lower.endswith("ed") and len(lower) > 5:
        stem = lower[:-2]
        variants.extend([stem, stem + "e"])
        if len(stem) > 2 and stem[-1] == stem[-2]:
            variants.append(stem[:-1])
    if lower.endswith("es") and len(lower) > 5:
        stem = lower[:-2]
        variants.extend([stem, stem + "e"])
    if lower.endswith("s") and len(lower) > 5:
        variants.append(lower[:-1])
    variants.append(lower)

    ordered = []
    for value in variants:
        if value not in ordered:
            ordered.append(value)
    return ordered


def pos_preferences(word: str, lemma: str) -> list[str]:
    lower = word.lower()
    for suffixes, preference in POS_PREFERENCE_BY_SUFFIX:
        if lower.endswith(suffixes) or lemma.endswith(suffixes):
            return preference
    return ["n", "a", "v", "r"]


def definition_for(wordnet: dict[str, list[WordnetEntry]], word: str, sentence: str) -> tuple[str, str] | None:
    lemmas = lemma_candidates(word)
    lower = word.lower().strip("'s")
    if lower in SURFACE_FIRST_WORDS and lower in lemmas:
        lemmas = [lower, *[lemma for lemma in lemmas if lemma != lower]]

    for lemma in lemmas:
        entries = wordnet.get(lemma)
        if not entries:
            continue
        contextual = choose_contextual_entry(lemma, entries, word, sentence)
        if contextual:
            return lemma, compact_spaces(contextual.definition)
        preferences = pos_preferences(word, lemma)
        for pos in preferences:
            for entry in entries:
                if entry.pos == pos:
                    return lemma, compact_spaces(entry.definition)
        return lemma, compact_spaces(entries[0].definition)
    return None


def choose_contextual_entry(lemma: str, entries: list[WordnetEntry], word: str, sentence: str) -> WordnetEntry | None:
    context = sentence.lower()
    lower = word.lower()
    if lemma == "parental":
        for entry in entries:
            if "relating to or characteristic" in entry.definition:
                return entry
    if lemma == "constant":
        for entry in entries:
            if "unvarying in nature" in entry.definition:
                return entry

    contextual_rules = [
        ("discriminate", ("against", "gender", "sex", "race"), "treat differently"),
        ("precipitate", ("may", "could", "cause", "gain", "crisis"), "bring about abruptly"),
        ("behavior", ("social", "teenage", "people", "children", "parents"), "the way a person behaves"),
        ("behaviour", ("social", "teenage", "people", "children", "parents"), "the way a person behaves"),
        ("aggressive", ("violent", "behaviour", "behavior", "drug", "attack"), "eager to fight"),
        ("average", ("on average", "per", "ratio"), "an intermediate scale value"),
        ("advanced", ("countries", "societies", "technology", "industry"), "highly developed"),
        ("expense", ("at the expense", "sacrifice", "cost"), "a detriment or sacrifice"),
        ("gender", ("women", "men", "sex", "female", "male"), "properties that distinguish organisms"),
        ("parental", ("parents", "children", "family", "home"), "relating to or characteristic"),
        ("pursue", ("growth", "goal", "career", "research", "development"), "carry out or participate"),
        ("sleeping", ("slept", "sleep", "hours", "night", "loss", "less"), "the state of being asleep"),
    ]
    for target_lemma, triggers, definition_hint in contextual_rules:
        if lemma != target_lemma:
            continue
        if not any(trigger in context for trigger in triggers):
            continue
        for entry in entries:
            if definition_hint in entry.definition:
                return entry

    if lower.endswith("ed") and not re.search(r"\b(?:be|am|is|are|was|were|been|being|feel|felt|seem|seemed)\s+\w+ed\b", context):
        for entry in entries:
            if entry.pos == "v":
                return entry
    return None


def looks_like_proper_name(word: str, sentence_start: int, start: int) -> bool:
    lower = word.lower().strip("'s")
    if lower in PROPER_OR_CONTEXT_WORDS:
        return True
    return word[:1].isupper() and start > sentence_start + 2


def is_valid_candidate(word: str, lemma: str, sentence_start: int, start: int) -> bool:
    lower = word.lower().strip("'s")
    if len(lemma) < 6 or len(lower) < 5:
        return False
    if lower in OCR_SUSPECTS or lemma in OCR_SUSPECTS:
        return False
    if lower in BASIC_SKIP_WORDS or lemma in BASIC_SKIP_WORDS:
        return False
    if lower in COMMON_WORDS or lemma in COMMON_WORDS:
        return False
    if looks_like_proper_name(word, sentence_start, start):
        return False
    if re.search(r"(.)\1\1", lower):
        return False
    if re.search(r"[^a-z'-]", lower):
        return False
    return True


def difficulty_score(word: str, lemma: str) -> float:
    length = len(lemma)
    score = length * 1.75

    if length >= 9:
        score += 4
    if length >= 12:
        score += 5
    if word.lower() != lemma:
        score += 1
    if lemma.endswith(("tion", "sion", "ment", "ness", "ity", "ance", "ence", "ship", "ism")):
        score += 5
    if lemma.endswith(("ous", "ive", "able", "ible", "al", "ial", "ic", "ary", "less")):
        score += 4
    if lemma.endswith(("ize", "ise", "ify", "ate")):
        score += 2
    if lemma in EASY_ACADEMIC_WORDS:
        score -= 18
    if lemma in COMMON_WORDS:
        score -= 40
    return score


def collect_candidates(paragraph: str, wordnet: dict[str, list[WordnetEntry]]) -> list[Candidate]:
    candidates: list[Candidate] = []
    for sentence_index, (left, right, sentence) in enumerate(sentence_spans(paragraph)):
        sentence_candidates = []
        for match in WORD_PATTERN.finditer(paragraph, left, right):
            word = match.group(1)
            found = definition_for(wordnet, word, sentence)
            if not found:
                continue
            lemma, definition = found
            if not is_valid_candidate(word, lemma, left, match.start()):
                continue
            sentence_candidates.append(
                Candidate(
                    start=match.start(),
                    end=match.end(),
                    word=word,
                    lemma=lemma,
                    definition=definition,
                    sentence=sentence,
                    sentence_index=sentence_index,
                    score=difficulty_score(word, lemma),
                )
            )

        sentence_candidates.sort(key=lambda item: (-item.score, item.start))
        for rank, candidate in enumerate(sentence_candidates, start=1):
            candidate.local_rank = rank
            candidates.append(candidate)
    return candidates


def select_targets(paragraph: str, wordnet: dict[str, list[WordnetEntry]], max_targets: int = 6) -> list[Candidate]:
    candidates = collect_candidates(paragraph, wordnet)
    selected: list[Candidate] = []
    used_lemmas: set[str] = set()
    sentence_counts: dict[int, int] = {}

    for rank_limit, minimum_score in [(1, 17), (2, 15), (3, 14), (4, 13), (99, 12)]:
        pool = [
            item
            for item in candidates
            if item.local_rank <= rank_limit
            and item.score >= minimum_score
            and item.lemma not in used_lemmas
            and sentence_counts.get(item.sentence_index, 0) < (2 if rank_limit > 1 else 1)
        ]
        pool.sort(key=lambda item: (-item.score, item.start))
        for item in pool:
            if len(selected) >= max_targets:
                break
            if item.lemma in used_lemmas or sentence_counts.get(item.sentence_index, 0) >= 2:
                continue
            selected.append(item)
            used_lemmas.add(item.lemma)
            sentence_counts[item.sentence_index] = sentence_counts.get(item.sentence_index, 0) + 1
        if len(selected) >= max_targets:
            break

    return sorted(selected[:max_targets], key=lambda item: item.start)


def make_id(value: str, used: set[str]) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")[:36] or "word"
    candidate = base
    index = 2
    while candidate in used:
        candidate = f"{base}-{index}"
        index += 1
    used.add(candidate)
    return candidate


def chunk_paragraph(paragraph: str, targets: list[dict]) -> list:
    chunks = []
    cursor = 0
    for target in sorted(targets, key=lambda item: item["_start"]):
        start = target["_start"]
        end = target["_end"]
        if start < cursor:
            continue
        if start > cursor:
            chunks.append(paragraph[cursor:start])
        chunks.append({"id": target["id"], "text": paragraph[start:end]})
        cursor = end
    if cursor < len(paragraph):
        chunks.append(paragraph[cursor:])
    return chunks


def passage_text(chunks: list) -> str:
    return "".join(chunk if isinstance(chunk, str) else chunk.get("text", "") for chunk in chunks)


def parse_passages(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    blocks = re.findall(r"  \{\n    id: .*?\n  \},", text, re.S)
    passages = []
    for block in blocks:
        chunks_match = re.search(r"chunks:\s*(\[.*?\]),\n\s*targets:", block, re.S)
        if not chunks_match:
            continue
        chunks = json.loads(chunks_match.group(1))
        item = {"paragraph": clean_visible_paragraph(passage_text(chunks))}
        for field in ["id", "level", "label", "title", "intro"]:
            field_match = re.search(rf'{field}: "(.*?)",', block)
            item[field] = field_match.group(1) if field_match else ""
        passages.append(item)
    return passages


def to_ts(value) -> str:
    return json.dumps(value, ensure_ascii=True, separators=(",", ": "))


def retarget_passages(passages: list[dict], wordnet: dict[str, list[WordnetEntry]]) -> list[dict]:
    updated = []
    low_target_count = []

    for passage in passages:
        paragraph = passage["paragraph"]
        selected = select_targets(paragraph, wordnet)
        used_ids = set()
        targets = []
        for candidate in selected:
            target_id = make_id(candidate.lemma, used_ids)
            targets.append(
                {
                    "id": target_id,
                    "word": candidate.word,
                    "definition": candidate.definition,
                    "sentence": candidate.sentence[:260],
                    "_start": candidate.start,
                    "_end": candidate.end,
                }
            )

        if len(targets) < 3:
            low_target_count.append((passage["id"], len(targets)))

        definition_ids = [target["id"] for target in targets]
        order = definition_ids[:]
        random.Random(SEED + sum(ord(char) for char in passage["id"])).shuffle(order)
        chunks = chunk_paragraph(paragraph, targets)
        public_targets = [{key: value for key, value in target.items() if not key.startswith("_")} for target in targets]
        updated.append({**passage, "chunks": chunks, "targets": public_targets, "definitionOrder": order})

    if low_target_count:
        preview = ", ".join(f"{pid}:{count}" for pid, count in low_target_count[:10])
        print(f"Warning: passages with fewer than 3 targets: {preview}")

    return updated


def render_base(passages: list[dict]) -> str:
    lines = [
        "export type Target = {",
        "  id: string;",
        "  word: string;",
        "  definition: string;",
        "  sentence: string;",
        "};",
        "",
        "export type PassageChunk = string | { id: string; text: string };",
        "",
        "export type Passage = {",
        "  id: string;",
        "  level: string;",
        "  label: string;",
        "  title: string;",
        "  intro: string;",
        "  chunks: PassageChunk[];",
        "  targets: Target[];",
        "  definitionOrder: string[];",
        "};",
        "",
        "export const passages: Passage[] = [",
    ]
    lines.extend(render_passage_blocks(passages))
    lines.append("];")
    lines.append("")
    return "\n".join(lines)


def render_extra(passages: list[dict]) -> str:
    lines = [
        'import type { Passage } from "./passages-data";',
        "",
        "export const cet6Passages: Passage[] = [",
    ]
    lines.extend(render_passage_blocks(passages))
    lines.append("];")
    lines.append("")
    return "\n".join(lines)


def render_passage_blocks(passages: list[dict]) -> list[str]:
    lines = []
    for passage in passages:
        lines.extend(
            [
                "  {",
                f'    id: {to_ts(passage["id"])},',
                f'    level: {to_ts(passage["level"])},',
                f'    label: {to_ts(passage["label"])},',
                f'    title: {to_ts(passage["title"])},',
                f'    intro: {to_ts(passage["intro"])},',
                f'    chunks: {to_ts(passage["chunks"])},',
                f'    targets: {to_ts(passage["targets"])},',
                f'    definitionOrder: {to_ts(passage["definitionOrder"])},',
                "  },",
            ]
        )
    return lines


def summarize(passages: list[dict], label: str) -> None:
    counts = [len(passage["targets"]) for passage in passages]
    selected_words = [
        target["word"].lower()
        for passage in passages
        for target in passage["targets"]
    ]
    easy_hits = sum(1 for word in selected_words if word in EASY_ACADEMIC_WORDS or word in COMMON_WORDS)
    print(
        f"{label}: {len(passages)} passages, "
        f"{sum(counts)} targets, min {min(counts)}, max {max(counts)}, "
        f"easy/common selected {easy_hits}"
    )


def main() -> None:
    if not WORDNET_DIR.exists():
        raise SystemExit("wordnet-db is not installed. Run npm install first.")

    wordnet = load_wordnet()
    base_path = PROJECT_ROOT / "app" / "passages-data.ts"
    extra_path = PROJECT_ROOT / "app" / "passages-cet6-extra.ts"

    base = retarget_passages(parse_passages(base_path), wordnet)
    extra = retarget_passages(parse_passages(extra_path), wordnet)

    base_path.write_text(render_base(base), encoding="utf-8")
    extra_path.write_text(render_extra(extra), encoding="utf-8")

    summarize(base, "base")
    summarize(extra, "cet6 extra")


if __name__ == "__main__":
    main()
