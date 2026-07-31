import json
import random
import re
import sys
from pathlib import Path

import pdfplumber

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None


MAX_LEVELS = 100
SEED = 20260730
EARLY_STOP_LEVELS = 105
PDF_LIMIT = 80
USE_PDFPLUMBER_FALLBACK = True

SKIP_TERMS = [
    "\u7b54\u6848",
    "\u89e3\u6790",
    "\u542c\u529b",
    "\u5199\u4f5c",
    "\u7ffb\u8bd1",
    "\u5408\u96c6",
    "\u901f\u67e5",
    "\u97f3\u9891",
]

SECTION_PATTERN = re.compile(
    r"Section\s+B\s+Directions:\s+In this section, you are going to read a passage with ten statements attached to it.*?(?=\n\s*Section\s+C|Questions\s+46\s+to\s+50|Part\s+IV|\Z)",
    re.I | re.S,
)
SECTION_C_PATTERN = re.compile(
    r"Section\s+C\s+Directions:\s+There are 2 passages in this section.*?(?=Part\s+IV|Part\s+IV\s+Translation|\Z)",
    re.I | re.S,
)
SECTION_C_PASSAGE_PATTERN = re.compile(
    r"Passage\s+(?:One|Two)\s+Questions\s+(\d+)\s+to\s+(\d+)\s+are based on the following passage\.",
    re.I,
)
PARA_PATTERN = re.compile(r"(?<![A-Za-z])([A-M])\s*[\)\uff09]\s+")
WORD_PATTERN = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")

DEFINITIONS = {
    "ability": "the power or skill to do something",
    "abuse": "cruel, violent, or harmful treatment",
    "acceptable": "good enough to be allowed or approved",
    "access": "the ability or right to get or use something",
    "account": "to explain or give a reason for something",
    "accurate": "correct and exact",
    "achieve": "to succeed in doing or getting something",
    "activity": "something that people do",
    "adapt": "to change in order to deal with new conditions",
    "adequate": "enough for a particular purpose",
    "adjust": "to change something slightly so it works better",
    "admit": "to accept that something is true",
    "adult": "a fully grown person",
    "affect": "to change or influence something",
    "aggressive": "angry, forceful, or ready to attack",
    "agriculture": "the work of farming and producing food",
    "aim": "to try or intend to achieve something",
    "alarmist": "causing unnecessary fear about danger",
    "alter": "to change something",
    "amount": "a quantity of something",
    "anxiety": "a feeling of worry or fear",
    "appropriate": "right or suitable for a situation",
    "approximately": "about or nearly",
    "argument": "a set of reasons used to support an idea",
    "associated": "connected with something",
    "attitude": "the way someone thinks or feels about something",
    "available": "able to be used or obtained",
    "beneficial": "having a good effect",
    "bias": "an unfair preference for or against someone",
    "boost": "to increase or improve something",
    "broader": "wider or including more things",
    "bullied": "treated in a cruel or threatening way repeatedly",
    "calorie": "a unit used to measure the energy in food",
    "career": "the work someone does over a long period",
    "casual": "relaxed and informal",
    "certain": "particular, but not always named",
    "challenge": "a difficult task or problem",
    "claim": "to say that something is true",
    "climate": "the usual weather conditions in a place",
    "colleague": "a person who works with you",
    "communication": "the act of sharing information or ideas",
    "community": "a group of people who live or work together",
    "commodity": "a basic product that can be bought and sold",
    "compared": "examined to show how things are similar or different",
    "complex": "having many connected parts and being difficult to understand",
    "complexity": "the state of having many connected parts",
    "concern": "a worry or something important to people",
    "conduct": "to organize or carry out an activity",
    "confined": "kept within a limited area",
    "consequence": "a result of an action or situation",
    "constantly": "all the time or very often",
    "consume": "to eat, drink, use, or buy something",
    "contact": "communication or interaction with someone",
    "continue": "to keep happening or keep doing something",
    "conventional": "following usual or traditional ways",
    "corporate": "related to a company or business",
    "corresponding": "matching or connected with something",
    "create": "to make something new",
    "creative": "able to make new things or ideas",
    "crucial": "extremely important",
    "culture": "the ideas, customs, and behavior of a group",
    "current": "happening or existing now",
    "decade": "a period of ten years",
    "decline": "a decrease or becoming worse",
    "delete": "to remove written or stored information",
    "demand": "a strong need for something",
    "depend": "to need or rely on something",
    "dependence": "the state of needing or relying on something",
    "desire": "a strong wish for something",
    "despite": "used to say that something happens although something else exists",
    "destroy": "to damage something so badly that it cannot be used",
    "digital": "using computer technology",
    "disadvantage": "something that makes a situation worse or less useful",
    "disease": "an illness that affects people, animals, or plants",
    "diversification": "the process of adding variety",
    "diversify": "to make or become more varied",
    "domestic": "related to the home or family",
    "drastically": "in a very great or sudden way",
    "drought": "a long period with little or no rain",
    "duration": "the length of time something lasts",
    "economic": "related to money, trade, or industry",
    "education": "the process of teaching and learning",
    "effective": "successful in producing the result wanted",
    "effort": "the physical or mental energy used to do something",
    "emerge": "to appear or become known",
    "emergence": "the process of appearing or becoming known",
    "employer": "a person or company that pays people to work",
    "endure": "to continue to exist or suffer something difficult",
    "engage": "to become involved in something",
    "engineering": "the work of designing and building things",
    "enhance": "to improve something",
    "equality": "the state of having the same rights or value",
    "evidence": "facts or information that show something is true",
    "evolution": "slow change and development over time",
    "exact": "completely correct or precise",
    "expand": "to become larger or to make something larger",
    "experience": "knowledge gained from doing or seeing things",
    "explore": "to examine or discuss something carefully",
    "exposure": "the state of being affected by something",
    "extended": "longer than usual or expected",
    "extinct": "no longer existing",
    "extreme": "very great or severe",
    "facility": "a building, service, or piece of equipment for a purpose",
    "factor": "one of the things that affects a result",
    "female": "relating to women or girls",
    "financial": "related to money",
    "formal": "serious, official, or following rules",
    "fraction": "a small part or amount of something",
    "freedom": "the right or ability to do what you want",
    "gender": "the state of being male, female, or another identity",
    "generation": "people born and living at about the same time",
    "generational": "relating to different age groups",
    "genetic": "related to genes or inherited features",
    "globally": "around the world",
    "gradually": "slowly over a period of time",
    "growth": "the process of increasing or developing",
    "handful": "a small number of people or things",
    "household": "related to a home and the people living there",
    "humanity": "all human beings",
    "identify": "to recognize or name someone or something",
    "impact": "an effect or influence",
    "implement": "to put a plan or system into use",
    "increase": "to become or make something larger in amount",
    "increasingly": "more and more over time",
    "independence": "the freedom to make your own decisions",
    "indicate": "to show or suggest something",
    "individual": "one person considered separately",
    "influence": "the power to affect someone or something",
    "information": "facts or details about something",
    "innovation": "a new idea, method, or product",
    "instant": "happening immediately",
    "interaction": "communication or activity between people or things",
    "international": "involving more than one country",
    "inventive": "good at creating new ideas or things",
    "irresistible": "too attractive or strong to be stopped",
    "issue": "an important subject or problem",
    "judgment": "the ability to make sensible decisions",
    "legal": "related to the law",
    "literacy": "the ability to read and write",
    "majority": "more than half of a group",
    "management": "the control and organization of something",
    "maximum": "the largest amount possible or allowed",
    "messiness": "a confusing or disorderly state",
    "method": "a way of doing something",
    "minimise": "to reduce something as much as possible",
    "minimize": "to reduce something as much as possible",
    "minority": "less than half of a group",
    "misguided": "based on wrong ideas or judgment",
    "networking": "the activity of communicating with others through a network",
    "nostalgia": "a warm feeling for the past",
    "notion": "an idea or belief",
    "obvious": "easy to see or understand",
    "opportunity": "a chance to do something",
    "organisation": "a group of people working together for a purpose",
    "organization": "a group of people working together for a purpose",
    "overall": "considering everything together",
    "parental": "related to parents",
    "participate": "to take part in an activity",
    "passionate": "having very strong feelings or interest",
    "percentage": "a part of a total expressed out of one hundred",
    "permanent": "lasting for a long time or forever",
    "permission": "approval that allows someone to do something",
    "perspective": "a way of thinking about something",
    "persistence": "the act of continuing despite difficulty",
    "persist": "to continue to exist",
    "physical": "related to the body or material things",
    "policy": "an official rule or plan",
    "positive": "good or useful",
    "potential": "possible, but not yet certain",
    "previous": "happening before the present time",
    "privacy": "the state of keeping personal information away from others",
    "probability": "how likely something is to happen",
    "prospect": "a chance of future success",
    "protect": "to keep someone or something safe",
    "provoke": "to cause a reaction, especially a strong one",
    "qualified": "having the right skill, status, or condition for something",
    "rare": "not common",
    "reality": "the real situation, not an imagined one",
    "recover": "to return to a normal state after a problem",
    "reduce": "to make something smaller or less",
    "reflect": "to show what something is like",
    "region": "an area or part of a country or the world",
    "reliable": "able to be trusted",
    "remain": "to continue to be in the same state",
    "remarkable": "unusual and worth noticing",
    "replace": "to take the place of something",
    "report": "to give information about something",
    "research": "careful study to discover new facts",
    "resistant": "not easily harmed or changed by something",
    "resource": "something useful that can help you",
    "risk": "the possibility that something bad may happen",
    "sample": "to try or examine a small part of something",
    "security": "safety from danger or lack of something",
    "serious": "important or worrying",
    "setting": "a control that changes how a device or app works",
    "severe": "very serious or bad",
    "sharply": "quickly and strongly",
    "significant": "large or important enough to be noticed",
    "skill": "an ability learned through practice",
    "social": "related to people and relationships",
    "sphere": "an area of activity or influence",
    "stable": "not likely to change suddenly",
    "standardisation": "the process of making things more similar or uniform",
    "standardization": "the process of making things more similar or uniform",
    "statutory": "required or created by law",
    "strategy": "a plan for achieving something",
    "struggle": "to try hard to do something difficult",
    "study": "a piece of research or careful examination",
    "suggest": "to show or say that something may be true",
    "supportive": "giving help or encouragement",
    "survey": "to ask people questions to collect information",
    "technology": "scientific knowledge used for practical purposes",
    "teenage": "related to people aged thirteen to nineteen",
    "temporary": "lasting for only a short time",
    "threat": "a possible danger",
    "trace": "a small sign that shows something was there",
    "traditional": "following old customs or beliefs",
    "trend": "a general direction of change",
    "usage": "the way something is used",
    "vary": "to be different in different situations",
    "vastly": "very greatly",
    "violent": "using physical force to hurt or damage",
    "virtually": "almost or nearly",
    "vulnerable": "easily hurt, damaged, or affected",
    "workplace": "a place where people work",
}

STOP_WORDS = {
    "about",
    "after",
    "again",
    "against",
    "among",
    "because",
    "before",
    "being",
    "between",
    "could",
    "every",
    "found",
    "going",
    "having",
    "might",
    "other",
    "people",
    "should",
    "something",
    "their",
    "there",
    "these",
    "things",
    "those",
    "through",
    "under",
    "which",
    "while",
    "would",
}


def ascii_clean(value):
    replacements = {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2014": "-",
        "\u2013": "-",
        "\u2212": "-",
        "\uff0c": ",",
        "\uff0e": ".",
        "\uff1a": ":",
        "\uff1b": ";",
        "\uff1f": "?",
        "\u3002": ".",
        "\u00a0": " ",
        "\u30fb": " ",
    }
    for source, target in replacements.items():
        value = value.replace(source, target)
    value = re.sub(r"[\uff08(][^\uff08\uff09()]*[\u4e00-\u9fff][^\uff08\uff09()]*[\uff09)]", " ", value)
    value = re.sub(r"[\u4e00-\u9fff]+", " ", value)
    value = value.replace("Ybu", "You")
    value = value.replace("fbr", "for")
    value = value.replace("fbods", "foods")
    value = value.replace("ifs ", "it's ")
    value = value.replace("corn and", "corn and")
    value = value.replace("com and", "corn and")
    value = value.replace("cornpared", "compared")
    value = value.replace("^^", '"')
    value = re.sub(r"\b(?:Further|Continued)?\s*\d+\s*-\s*20\d{2}\s+\d{1,2}\b", " ", value)
    value = re.sub(r"\b20\d{2}\s+\d{1,2}\s*-\s*\d+\b", " ", value)
    value = re.sub(r"\s+", " ", value).strip()
    return value


def normalize_word(word):
    lower = word.lower().strip("'")
    if lower in DEFINITIONS:
        return lower
    if lower.endswith("'s") and lower[:-2] in DEFINITIONS:
        return lower[:-2]
    if lower.endswith("ies") and lower[:-3] + "y" in DEFINITIONS:
        return lower[:-3] + "y"
    if lower.endswith("ied") and lower[:-3] + "y" in DEFINITIONS:
        return lower[:-3] + "y"
    if lower.endswith("ing"):
        stem = lower[:-3]
        if stem in DEFINITIONS:
            return stem
        if stem + "e" in DEFINITIONS:
            return stem + "e"
        if len(stem) > 2 and stem[-1] == stem[-2] and stem[:-1] in DEFINITIONS:
            return stem[:-1]
    if lower.endswith("ed"):
        stem = lower[:-2]
        if stem in DEFINITIONS:
            return stem
        if stem + "e" in DEFINITIONS:
            return stem + "e"
        if len(stem) > 2 and stem[-1] == stem[-2] and stem[:-1] in DEFINITIONS:
            return stem[:-1]
    if lower.endswith("es"):
        stem = lower[:-2]
        if stem in DEFINITIONS:
            return stem
        if stem + "e" in DEFINITIONS:
            return stem + "e"
    if lower.endswith("s") and len(lower) > 4 and lower[:-1] in DEFINITIONS:
        return lower[:-1]
    return None


def clean_section_text(text):
    text = re.sub(r"\[\[PAGE \d+\]\]", " ", text)
    text = re.sub(r"(?m)^\s*(?:[^\x00-\x7F]{1,10}\s*)?20\d{2}[^\n]{0,120}\d+\s*$", " ", text)
    return ascii_clean(text)

    text = re.sub(r"\[\[PAGE \d+\]\]", " ", text)
    text = re.sub(r"[•·]\s*20\d{2}.*?\d+\s*", " ", text)
    return ascii_clean(text)


def extract_pdf_text(path):
    if PdfReader is not None:
        parts = []
        try:
            reader = PdfReader(str(path))
            for page in reader.pages:
                try:
                    parts.append(page.extract_text() or "")
                except Exception:
                    parts.append("")
            text = "\n".join(parts)
            if len(text) > 800:
                return text
        except Exception:
            pass
        if not USE_PDFPLUMBER_FALLBACK:
            return "\n".join(parts)

    parts = []
    try:
        with pdfplumber.open(path) as doc:
            for page in doc.pages:
                try:
                    parts.append(page.extract_text() or "")
                except Exception:
                    parts.append("")
    except Exception:
        return ""
    return "\n".join(parts)


def split_section(section):
    section = clean_section_text(section)
    title_match = re.search(r"Answer Sheet 2\.\s*(.*?)\s+A\s*[\)\uff09]", section, re.S)
    if not title_match:
        return None, []

    title = ascii_clean(title_match.group(1))
    body = section[title_match.end() - 2 :]
    questions = re.search(r"\b36\s*[\.\uff0e]\s+", body)
    if questions:
        body = body[: questions.start()]

    matches = list(PARA_PATTERN.finditer(body))
    paragraphs = []
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(body)
        paragraph = ascii_clean(body[start:end])
        words = WORD_PATTERN.findall(paragraph)
        if 35 <= len(words) <= 190 and is_clean_paragraph(paragraph):
            paragraphs.append((match.group(1), paragraph))
    return title, paragraphs


def is_clean_paragraph(paragraph):
    if re.search(r"\b(?:Directions|Questions|Answer Sheet|Part III|Part IV|Section [ABC])\b", paragraph, re.I):
        return False
    if re.search(r"\b\d{1,2}\s*[\.\uff0e]\s*(?:What|Why|Which|How|According|The author|What can)", paragraph):
        return False
    if paragraph.count("?") > 1:
        return False
    if re.search(r"[$&^]{2,}|[A-Za-z]\s{0,2}-\s{0,2}20\d{2}|\b20\d{2}\s+\d+\s+-\s+\d+\b", paragraph):
        return False
    letters = len(re.findall(r"[A-Za-z]", paragraph))
    if letters / max(len(paragraph), 1) < 0.55:
        return False
    return True


def split_section_c(section):
    section = re.sub(r"\[\[PAGE \d+\]\]", " ", section)
    markers = list(SECTION_C_PASSAGE_PATTERN.finditer(section))
    passages = []
    for index, marker in enumerate(markers):
        question_start = marker.group(1)
        start = marker.end()
        next_marker = markers[index + 1].start() if index + 1 < len(markers) else len(section)
        question_marker = re.search(rf"\n\s*{question_start}\s*[\.\uff0e]\s+", section[start:next_marker])
        end = start + question_marker.start() if question_marker else next_marker
        article = section[start:end].strip()
        title = "Section C Passage One" if index == 0 else "Section C Passage Two"
        passages.extend(split_plain_article(title, article))
    return passages


def split_plain_article(title, article):
    article = article.replace("\r\n", "\n").replace("\r", "\n")
    raw_lines = [line.strip() for line in article.split("\n") if line.strip()]
    cleaned_lines = []
    for line in raw_lines:
        if re.search(r"20\d{2}.*\d+\s*$", line):
            continue
        if re.match(r"^[A-D]\)", line):
            continue
        cleaned_lines.append(line)

    paragraphs = []
    current = ""
    for line in cleaned_lines:
        if not current:
            current = line
            continue
        current_words = WORD_PATTERN.findall(current)
        line_words = WORD_PATTERN.findall(line)
        begins_sentence = bool(re.match(r'^[A-Z"\']', line))
        if len(current_words) >= 45 and current.rstrip().endswith((".", "?", "!", '"')) and begins_sentence:
            paragraphs.append(ascii_clean(current))
            current = line
        else:
            current = f"{current} {line}"
    if current:
        paragraphs.append(ascii_clean(current))

    sentence_chunks = []
    for paragraph in paragraphs:
        words = WORD_PATTERN.findall(paragraph)
        if 35 <= len(words) <= 190:
            if is_clean_paragraph(paragraph):
                sentence_chunks.append(paragraph)
        elif len(words) > 190:
            sentences = re.split(r"(?<=[.!?])\s+", paragraph)
            chunk = []
            for sentence in sentences:
                chunk.append(sentence)
                if len(WORD_PATTERN.findall(" ".join(chunk))) >= 70:
                    cleaned_chunk = ascii_clean(" ".join(chunk))
                    if is_clean_paragraph(cleaned_chunk):
                        sentence_chunks.append(cleaned_chunk)
                    chunk = []
            cleaned_chunk = ascii_clean(" ".join(chunk))
            if len(WORD_PATTERN.findall(cleaned_chunk)) >= 35 and is_clean_paragraph(cleaned_chunk):
                sentence_chunks.append(cleaned_chunk)

    return [(title, paragraph) for paragraph in sentence_chunks]


def split_fallback_reading(text):
    parts = []
    matches = list(re.finditer(r"Part\s+III\s+Reading\s+Comprehension", text, re.I))
    for index, match in enumerate(matches):
        start = match.end()
        next_part = re.search(r"Part\s+IV|Translation|Writing", text[start:], re.I)
        end = start + next_part.start() if next_part else len(text)
        parts.append(text[start:end])

    if not parts:
        parts = [text]

    paragraphs = []
    for part in parts:
        part = re.sub(r"Section\s+[ABC].*?(?=\n)", " ", part, flags=re.I)
        part = re.sub(r"Directions:.*?(?=\n)", " ", part, flags=re.I)
        part = re.sub(r"Questions\s+\d+\s+to\s+\d+.*?(?=\n)", " ", part, flags=re.I)
        paragraphs.extend(split_plain_article("CET-6 Reading Paragraph", part))
    return paragraphs


def make_id(value):
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value[:42] or "word"


def choose_targets(paragraph):
    candidates = []
    used_bases = set()
    for match in WORD_PATTERN.finditer(paragraph):
        word = match.group(0)
        base = normalize_word(word)
        if not base or base in used_bases or base in STOP_WORDS:
            continue
        if len(base) < 5:
            continue
        score = len(base)
        if base in {"impact", "access", "policy", "privacy", "literacy", "climate", "evidence", "strategy", "dependence", "vulnerable"}:
            score += 5
        candidates.append((score, match.start(), word, base))
        used_bases.add(base)

    candidates.sort(key=lambda item: (-item[0], item[1]))
    picked = sorted(candidates[:6], key=lambda item: item[1])
    if len(picked) < 6:
        return []

    targets = []
    for _, start, word, base in picked:
        target_id = make_id(base)
        targets.append(
            {
                "id": target_id,
                "word": word,
                "definition": DEFINITIONS[base],
                "sentence": sentence_for(paragraph, start),
            }
        )
    return targets


def sentence_for(paragraph, index):
    left = max(paragraph.rfind(". ", 0, index), paragraph.rfind("? ", 0, index), paragraph.rfind("! ", 0, index))
    right_candidates = [paragraph.find(marker, index) for marker in [".", "?", "!"]]
    right_candidates = [value for value in right_candidates if value != -1]
    start = left + 2 if left != -1 else 0
    end = min(right_candidates) + 1 if right_candidates else len(paragraph)
    sentence = paragraph[start:end].strip()
    return sentence[:240]


def chunk_paragraph(paragraph, targets):
    chunks = []
    cursor = 0
    occupied = []
    for target in targets:
        word = re.escape(target["word"])
        pattern = re.compile(rf"(?<![A-Za-z]){word}(?![A-Za-z])")
        match = pattern.search(paragraph, cursor)
        if not match:
            match = pattern.search(paragraph)
        if not match:
            continue
        if any(not (match.end() <= a or match.start() >= b) for a, b, _ in occupied):
            continue
        occupied.append((match.start(), match.end(), target))

    occupied.sort(key=lambda item: item[0])
    for start, end, target in occupied:
        if start > cursor:
            chunks.append(paragraph[cursor:start])
        chunks.append({"id": target["id"], "text": paragraph[start:end]})
        cursor = end
    if cursor < len(paragraph):
        chunks.append(paragraph[cursor:])
    return chunks


def paragraph_key(paragraph):
    return re.sub(r"\W+", "", paragraph.lower())[:220]


def load_excluded_keys(path):
    path = Path(path)
    if not path.exists():
        return set()

    text = path.read_text(encoding="utf-8")
    keys = set()
    for match in re.finditer(r"chunks:\s*(\[.*?\]),\n\s*targets:", text, re.S):
        try:
            chunks = json.loads(match.group(1))
        except json.JSONDecodeError:
            continue
        paragraph = "".join(chunk if isinstance(chunk, str) else chunk.get("text", "") for chunk in chunks)
        keys.add(paragraph_key(paragraph))
    return keys


def exam_label(path):
    text = str(path)
    if "\u516d\u7ea7" in text or "\u82f1\u8bed6\u7ea7" in text:
        return "CET-6 Reading"
    return "CET-4 Reading"


def extract_passages(source_root, pdf_limit=PDF_LIMIT, early_stop=EARLY_STOP_LEVELS, excluded_keys=None):
    source_root = Path(source_root)
    raw_levels = []
    seen_paragraphs = set(excluded_keys or [])

    def year_score(path):
        years = [int(value) for value in re.findall(r"20\d{2}", str(path))]
        return max(years) if years else 0

    def should_skip(path):
        text = str(path)
        return any(term in text for term in SKIP_TERMS)

    def looks_like_original_exam(path):
        text = str(path)
        name = path.name
        has_exam_context = "\u56db\u7ea7\u771f\u9898" in text or "\u516d\u7ea7\u771f\u9898" in text
        has_exam_name = "\u771f\u9898" in name or "\u5927\u5b66\u82f1\u8bed6\u7ea7\uff08\u5377" in name
        return has_exam_context and has_exam_name

    all_pdf_paths = [
        path
        for path in source_root.rglob("*.pdf")
        if path.stat().st_size <= 16_000_000 and looks_like_original_exam(path)
    ]
    clean_pdf_paths = [path for path in all_pdf_paths if not should_skip(path)]
    backup_pdf_paths = [path for path in all_pdf_paths if should_skip(path)]
    clean_pdf_paths.sort(key=lambda path: (-year_score(path), path.stat().st_size, str(path)))
    backup_pdf_paths.sort(key=lambda path: (-year_score(path), path.stat().st_size, str(path)))
    pdf_paths = clean_pdf_paths + backup_pdf_paths

    pdf_paths = pdf_paths[:pdf_limit]

    for file_index, pdf_path in enumerate(pdf_paths, start=1):
        if pdf_path.stat().st_size > 16_000_000:
            continue
        print(f"Scanning {file_index:02d}/{len(pdf_paths):02d}: {pdf_path.name}", flush=True)
        full_text = extract_pdf_text(pdf_path)
        english_word_count = len(WORD_PATTERN.findall(full_text))
        if (
            "you are going to read a passage with ten statements attached" not in full_text.lower()
            and "there are 2 passages in this section" not in full_text.lower()
            and "reading comprehension" not in full_text.lower()
            and english_word_count < 500
        ):
            continue
        added_for_pdf = 0
        for section_match in SECTION_PATTERN.finditer(full_text):
            title, paragraphs = split_section(section_match.group(0))
            if not title:
                continue
            for letter, paragraph in paragraphs:
                key = paragraph_key(paragraph)
                if key in seen_paragraphs:
                    continue
                seen_paragraphs.add(key)
                targets = choose_targets(paragraph)
                if len(targets) != 6:
                    continue
                raw_levels.append(
                    {
                        "source": str(pdf_path),
                        "label": exam_label(pdf_path),
                        "title": title,
                        "letter": letter,
                        "paragraph": paragraph,
                        "targets": targets,
                    }
                )
                added_for_pdf += 1
        for section_match in SECTION_C_PATTERN.finditer(full_text):
            for title, paragraph in split_section_c(section_match.group(0)):
                key = paragraph_key(paragraph)
                if key in seen_paragraphs:
                    continue
                seen_paragraphs.add(key)
                targets = choose_targets(paragraph)
                if len(targets) != 6:
                    continue
                raw_levels.append(
                    {
                        "source": str(pdf_path),
                        "label": exam_label(pdf_path),
                        "title": title,
                        "letter": "",
                        "paragraph": paragraph,
                        "targets": targets,
                    }
                )
                added_for_pdf += 1
        for title, paragraph in split_fallback_reading(full_text):
            key = paragraph_key(paragraph)
            if key in seen_paragraphs:
                continue
            seen_paragraphs.add(key)
            targets = choose_targets(paragraph)
            if len(targets) != 6:
                continue
            raw_levels.append(
                {
                    "source": str(pdf_path),
                    "label": exam_label(pdf_path),
                    "title": title,
                    "letter": "",
                    "paragraph": paragraph,
                    "targets": targets,
                }
            )
            added_for_pdf += 1
        if added_for_pdf:
            print(f"Imported {added_for_pdf:2d} paragraphs from {pdf_path.name}", flush=True)
        if len(raw_levels) >= early_stop:
            return raw_levels
    return raw_levels


def to_ts_string(value):
    return json.dumps(value, ensure_ascii=True)


def write_typescript(levels, out_path, id_prefix="cet-reading", start_index=1, export_name="passages", include_types=True):
    if include_types:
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
            f"export const {export_name}: Passage[] = [",
        ]
    else:
        lines = [
            'import type { Passage } from "./passages-data";',
            "",
            f"export const {export_name}: Passage[] = [",
        ]

    for offset, level in enumerate(levels):
        index = start_index + offset
        ids = [target["id"] for target in level["targets"]]
        random.Random(SEED + index).shuffle(ids)
        chunks = chunk_paragraph(level["paragraph"], level["targets"])
        source_title = level["title"].replace("Ybu", "You")
        lines.extend(
            [
                "  {",
                f'    id: "{id_prefix}-{index:03d}",',
                f'    level: "Passage {index}",',
                f"    label: {to_ts_string(level['label'])},",
                f"    title: {to_ts_string(source_title)},",
                f"    intro: {to_ts_string(('Paragraph ' + level['letter'] + ' from a CET reading passage.') if level['letter'] else 'A paragraph from a CET reading passage.')},",
                f"    chunks: {to_ts_string(chunks)},",
                f"    targets: {to_ts_string(level['targets'])},",
                f"    definitionOrder: {to_ts_string(ids)},",
                "  },",
            ]
        )
    lines.append("];")
    lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main():
    if len(sys.argv) < 2:
        print("Usage: import_cet_long_reading.py <source-root> [options]", file=sys.stderr)
        raise SystemExit(2)

    source_root = Path(sys.argv[1])
    options = {
        "--out": "app/passages-data.ts",
        "--max-levels": str(MAX_LEVELS),
        "--early-stop": str(EARLY_STOP_LEVELS),
        "--pdf-limit": str(PDF_LIMIT),
        "--id-prefix": "cet-reading",
        "--start-index": "1",
        "--export-name": "passages",
        "--types": "full",
        "--exclude-data": "",
        "--allow-partial": "no",
        "--fast-only": "no",
    }
    args = sys.argv[2:]
    index = 0
    while index < len(args):
        key = args[index]
        if key not in options or index + 1 >= len(args):
            raise SystemExit(f"Unknown or incomplete option: {key}")
        options[key] = args[index + 1]
        index += 2

    max_levels = int(options["--max-levels"])
    early_stop = int(options["--early-stop"])
    pdf_limit = int(options["--pdf-limit"])
    start_index = int(options["--start-index"])
    include_types = options["--types"] == "full"
    excluded_keys = load_excluded_keys(options["--exclude-data"]) if options["--exclude-data"] else set()
    global USE_PDFPLUMBER_FALLBACK
    USE_PDFPLUMBER_FALLBACK = options["--fast-only"].lower() not in {"yes", "true", "1"}

    levels = extract_passages(source_root, pdf_limit=pdf_limit, early_stop=early_stop, excluded_keys=excluded_keys)
    random.Random(SEED).shuffle(levels)
    selected = levels[:max_levels]
    if len(selected) < max_levels and options["--allow-partial"].lower() not in {"yes", "true", "1"}:
        raise SystemExit(f"Only {len(selected)} valid paragraph levels were extracted.")

    out_path = Path(options["--out"])
    write_typescript(
        selected,
        out_path,
        id_prefix=options["--id-prefix"],
        start_index=start_index,
        export_name=options["--export-name"],
        include_types=include_types,
    )
    print(f"Extracted {len(levels)} valid paragraph levels.")
    print(f"Wrote {len(selected)} levels to {out_path}.")


if __name__ == "__main__":
    main()
