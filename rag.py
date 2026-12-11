"""F-1 Compass: search the documents (PDF, Markdown or text files) in the documents folder and answer from them, with citations.

Same idea as Updated_F1_Compass_RAG_local.ipynb (passages of about 250 tokens, top 5 retrieved,
gpt-5.4-mini answers under the same rules), rebuilt to install anywhere in a minute:
- PDF text comes from pypdf (pure Python) instead of Docling (needs PyTorch and OpenCV).
- Passages are embedded with OpenAI's text-embedding-3-small instead of a local bge model
  (needs PyTorch), and searched with numpy instead of Chroma. The same OpenAI key is used.
So the whole app needs only: streamlit, openai, pypdf, numpy, python-dotenv.

Each PDF is a saved web page. Its title, agency, web address, date and any notice (for example
"enjoined and stayed") are read from the PDF once and saved to sources.csv, which the team can
check and correct. Answers cite those pages, never PDF page numbers.
"""

from __future__ import annotations

import csv
import json
import os
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterator

import numpy as np
from dotenv import load_dotenv

from prompts import (ACT_RULES, CONDENSE, GLOSSARY, NOT_IN_DOCUMENT, PROMPTS, RERANK, RERANK_GATE,  # noqa: F401
                     RULES_CAREFUL, RULES_COMPLETE, RULES_NEW, RULES_ORIGINAL, RULES_USEFUL, SCOPES)

# ---------------------------------------------------------------- settings
LLM_MODEL = "gpt-5.4-mini"                 # answers questions (same as the notebook)
EMBED_MODEL = "text-embedding-3-small"     # turns passages and questions into vectors for search
TOP_K = 8                                  # passages handed to the model (8 beat 5 in evaluation run 3)
CHUNK_CHARS = 1000                         # about 250 tokens per passage, like the notebook
OVERLAP_CHARS = 150                        # passages share a little text so no rule is cut in half
LOW_MATCH = 0.35   # below this best-match score the app warns the match is weak (tune from real questions)

# How passages are found. evaluate.py compares these on the test questions.
#   "embed"  - meaning only: OpenAI embeddings (the original app)
#   "hybrid" - embeddings + BM25 keyword search, merged by rank, so exact terms like "I-983" or "90 days" count
#   "rerank" - hybrid finds CANDIDATES passages, then LLM_MODEL scores each against the question and keeps TOP_K
#   "cross"  - hybrid, then a local cross-encoder reranks (needs: pip install sentence-transformers, ~1 GB)
#   "gate"   - "rerank", and the same reranking call also sorts the question into one of three kinds (SCOPES):
#              an F-1 question is answered as usual; a request to act or guarantee gets a short "No, I can't";
#              anything outside U.S. F-1 rules gets the decline sentence with no answer call at all
PROMPT = "complete"    # which answer instructions the app uses (see PROMPTS in prompts.py)
RULES = PROMPTS[PROMPT]
RETRIEVAL = "gate"                         # evaluation run 4: all 10 decline questions right, no real questions sent away
CANDIDATES = 30                            # passages a reranker looks at (20 until evaluation run 8)
STATUS_NOTES = True    # also give the model, with every question, the opening passage of each document that has a
                       # notice in sources.csv (blocked, vacated or outdated guidance), so it never misses a recent
                       # change just because search didn't find that passage. Edit the notices in sources.csv.
RRF_K = 60                                 # standard constant for merging two rankings (reciprocal rank fusion)
CROSS_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"

INDEX_FILE = "f1_index.npz"                # saved passages + vectors; rebuilt only for new or changed PDFs
SOURCES_FILE = "sources.csv"               # one row per PDF: title, agency, link, date, notice

DISCLAIMER = ("This is general information, not legal advice. For questions about your individual "
              "situation, contact your school's Designated School Official (DSO) or international student office.")

PERSONAL_INFO_RE = re.compile(
    r"\b(provide|share|tell me|send|what is|what's|confirm)\b[^.?!]{0,40}\byour\b[^.?!]{0,30}"
    r"\b(name|sevis|passport|date of birth|birth ?date|i-94|student id|address|visa number|case number|ssn|social security)\b",
    re.IGNORECASE)
CITE_RE = re.compile(r"\[(\d+)\]")


# ---------------------------------------------------------------- the API key
def load_api_key(folder: Path) -> bool:
    """OPENAI_API_KEY from the environment, or a .env / env.txt file in the folder. True if set."""
    load_dotenv(folder / ".env")
    load_dotenv(folder / "env.txt")
    return bool(os.environ.get("OPENAI_API_KEY"))


def save_api_key(folder: Path, key: str) -> None:
    (folder / ".env").write_text(f"OPENAI_API_KEY={key.strip()}\n", encoding="utf-8")


CERT_VARS = ("SSL_CERT_FILE", "SSL_CERT_DIR", "REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE")


def drop_broken_cert_settings() -> list[str]:
    """Some setups (Anaconda, old installers) leave settings pointing to certificate files that no
    longer exist, and every secure connection then fails with "No such file or directory".
    Ignore those settings so the standard certificates are used."""
    dropped = []
    for var in CERT_VARS:
        value = os.environ.get(var)
        if value is not None and not Path(value).exists():
            os.environ.pop(var)
            dropped.append(var)
    return dropped


def app_folder() -> Path:
    """The folder this file is in: sources.csv, the index and the documents folder live next to it."""
    return Path(__file__).resolve().parent


DOCS_FOLDER = "documents"                  # the F-1 documents go in this subfolder of the app folder


def documents_folder(folder: Path) -> Path:
    """Where the documents are: the documents subfolder, or the app folder itself if there is none
    (the layout before December 2026, so an older copy of the folder still works)."""
    sub = folder / DOCS_FOLDER
    return sub if sub.is_dir() else folder


DOC_TYPES = (".pdf", ".md", ".markdown", ".txt")
NOT_SOURCES = {"readme.md", "requirements.txt"}   # the app's own files, not F-1 documents


def list_documents(folder: Path) -> list[Path]:
    """Every PDF, Markdown or text file directly in the documents folder (any capitalization of the
    extension), except hidden files, subfolders and the app's own README / requirements."""
    return sorted(p for p in documents_folder(folder).iterdir()
                  if p.is_file() and p.suffix.lower() in DOC_TYPES and not p.name.startswith(".")
                  and p.name.lower() not in NOT_SOURCES)


def icloud_placeholders(folder: Path) -> list[str]:
    """Documents iCloud has moved off this Mac: only a hidden ".name.pdf.icloud" stand-in is left."""
    names = (p.name[1:-len(".icloud")] for p in documents_folder(folder).glob(".*.icloud"))
    return sorted(n for n in names if Path(n).suffix.lower() in DOC_TYPES)


def pdf_fingerprint(folder: Path) -> str:
    """Names and sizes of the PDFs, plus when sources.csv was saved. Changes when a PDF is added,
    removed or replaced, or the team edits sources.csv. Reads no file contents, so it is instant."""
    parts = [f"{p.name}:{p.stat().st_size}" for p in list_documents(folder)]
    src = folder / SOURCES_FILE
    parts.append(f"sources:{int(src.stat().st_mtime) if src.exists() else 0}")
    return "|".join(parts)


# ---------------------------------------------------------------- reading a PDF
# A page printed from a browser starts or ends with "11/15/26, 2:58 PM  Page title | Site"
# and "https://the-page-address  1/6". Those lines name the source; they are not content.
HEADER_RE = re.compile(r"^\s*\d{1,2}/\d{1,2}/\d{2,4},\s*\d{1,2}:\d{2}\s*(?:AM|PM)?\s+(?P<title>.+?)\s*$", re.I)
FOOTER_RE = re.compile(r"^\s*(?P<url>https?://\S+)\s+\d+\s*/\s*\d+\s*$")
NOTICE_WORDS = re.compile(r"\b(enjoined|stayed|rescinded|superseded|withdrawn|vacated|no longer in effect|"
                          r"should not be relied)\b", re.I)
SENTENCE_END = re.compile(r"(?<![\s(.][A-Z])\.(?=\s+[A-Z][a-z]|\s*$)")   # not "D. Mass", not "Ass'n. of"


def find_notice(text: str) -> tuple[str, int]:
    """A sentence on page 1 saying the document is not in effect, and where it ends."""
    if not (m := NOTICE_WORDS.search(text[:1500])):
        return "", 0
    start = max(text.rfind(". ", 0, m.start()) + 2, 0) if text.rfind(". ", 0, m.start()) >= 0 else 0
    end_m = SENTENCE_END.search(text, m.end())
    end = end_m.end() if end_m else len(text)
    return text[start:end].strip(), end
DATE_RE = re.compile(r"(?:Current as of|^\s*Date:|Last (?:updated|reviewed):?)\s*([A-Z][a-z]+ \d{1,2}, \d{4})", re.M)

AGENCIES = [  # (web domain, name shown to students); specific domains first
    ("studyinthestates.dhs.gov", "Study in the States (DHS / SEVP)"),
    ("uscis.gov", "U.S. Citizenship and Immigration Services (USCIS)"),
    ("ice.gov", "U.S. Immigration and Customs Enforcement (ICE) / SEVP"),
    ("state.gov", "U.S. Department of State"),
    ("cbp.gov", "U.S. Customs and Border Protection (CBP)"),
    ("dhs.gov", "U.S. Department of Homeland Security (DHS)"),
    ("federalregister.gov", "Federal Register"),
    ("ecfr.gov", "Electronic Code of Federal Regulations (eCFR)"),
    ("dol.gov", "U.S. Department of Labor"),
    ("irs.gov", "Internal Revenue Service (IRS)"),
]
SITE_NAMES = {"uscis": AGENCIES[1][1], "ice": AGENCIES[2][1], "study in the states": AGENCIES[0][1],
              "dhs": AGENCIES[5][1], "federal register": AGENCIES[6][1], "ecfr": AGENCIES[7][1]}


def agency_for_url(url: str) -> str:
    from urllib.parse import urlparse
    host = urlparse(url).netloc.lower().removeprefix("www.")
    for domain, name in AGENCIES:
        if host == domain or host.endswith("." + domain):
            return name
    return host


def short_name(url: str, agency: str) -> str:
    """A citation link's label: the site ('uscis', 'ice') or the agency's acronym."""
    from urllib.parse import urlparse
    host = urlparse(url).netloc.lower().removeprefix("www.") if url else ""
    if host:
        return host.split(".")[0]
    acronym = re.findall(r"\(([A-Z]{2,6})\)", agency or "")
    return acronym[-1].lower() if acronym else "source"


def read_pdf(path: Path) -> tuple[list[str], dict[str, str]]:
    """The PDF's pages as clean text, and what it says about its source."""
    from pypdf import PdfReader
    try:
        reader = PdfReader(str(path))
        raw = [page.extract_text() or "" for page in reader.pages]
    except OSError as err:  # e.g. a timeout when iCloud hasn't downloaded the file
        raise RuntimeError(
            f"Couldn't read {path.name} ({err}). If this folder is in iCloud Drive, Dropbox or OneDrive, "
            "the file may not be on this computer yet: move the folder to your home folder, then refresh.") from err

    urls, headers, pages = [], [], []
    for text in raw:
        kept = []
        for line in text.splitlines():
            if m := FOOTER_RE.match(line):
                urls.append(m["url"])
            elif m := HEADER_RE.match(line):
                headers.append(m["title"])
            else:
                kept.append(line)
        pages.append("\n".join(kept))

    first = pages[0] if pages else ""
    url = max(set(urls), key=urls.count) if urls else ""
    header = max(set(headers), key=headers.count) if headers else ""
    title, _, site = header.rpartition(" | ") if " | " in header else (header, "", "")

    # Without a printed header, use the file name ("Title _ Site.pdf" when a browser saved it).
    stem = re.sub(r"\s*\(\d+\)$", "", path.stem)
    if not title and " _ " in stem:
        title, _, site = stem.rpartition(" _ ")
    flat = " ".join(first.split())
    notice, notice_end = find_notice(flat)
    if not title:  # e.g. a broadcast message: the text after any notice, up to "To:" / "Date:"
        lead = re.split(r"\s(?:To|Date|From|BCM Number):", flat[notice_end:] if notice else flat)[0].strip()
        title = lead[:150] if 0 < len(lead) <= 150 else stem

    agency = agency_for_url(url) if url else SITE_NAMES.get(site.strip().lower(), site.strip())
    if not agency:
        if re.search(r"Student and Exchange Visitor Program|\bSEVP\b", first):
            agency = AGENCIES[2][1]
        elif "USCIS" in first:
            agency = AGENCIES[1][1]
    date = DATE_RE.search("\n".join(pages))
    return pages, {"title": title.strip(), "agency": agency, "url": url,
                   "date": date.group(1) if date else "",
                   "notice": notice}


SOURCE_LINE_RE = re.compile(r"^\s*(source|url|link|retrieved from|available at)\b", re.I)
MD_LINK_RE = re.compile(r"!?\[([^\]]*)\]\((https?://[^)\s]+)[^)]*\)")
URL_IN_TEXT_RE = re.compile(r"https?://[^\s)>\]\"']+")


def read_text_document(path: Path) -> tuple[list[str], dict[str, str]]:
    """A Markdown or text file, and what it says about its source. Recognized, if present:
    front matter (---  title: / url: / source: / agency: / date:  ---), the first "# " heading as the
    title, and a line like "Source: https://..." for the link."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as err:  # e.g. a timeout when iCloud hasn't downloaded the file
        raise RuntimeError(
            f"Couldn't read {path.name} ({err}). If this folder is in iCloud Drive, Dropbox or OneDrive, "
            "the file may not be on this computer yet: move the folder to your home folder, then refresh.") from err

    meta: dict[str, str] = {}
    if text.startswith("---"):
        head, sep, rest = text[3:].partition("\n---")
        if sep:
            for line in head.splitlines():
                key, colon, value = line.partition(":")
                if colon:
                    meta[key.strip().lower()] = value.strip().strip("\"'")
            text = rest.lstrip("-\n")

    url = meta.get("url") or meta.get("source") or meta.get("link") or ""
    if not url.startswith("http"):
        source_line = next((l for l in text.splitlines()[:40] if SOURCE_LINE_RE.match(l.strip("*_ >"))), "")
        found = URL_IN_TEXT_RE.search(source_line) or (URL_IN_TEXT_RE.search(text[:600]) if not url else None)
        url = found.group(0).rstrip(".,;") if found else ""
    heading = re.search(r"^\s*#\s+(.+?)\s*#*\s*$", text, re.M)
    stem = re.sub(r"\s*\(\d+\)$", "", path.stem)
    title = meta.get("title") or (heading.group(1).strip() if heading else "")
    site = ""
    if not title:
        title, _, site = stem.rpartition(" _ ") if " _ " in stem else (stem, "", "")

    plain = MD_LINK_RE.sub(r"\1", text)                       # [words](link) -> words
    plain = re.sub(r"^\s{0,3}(#{1,6}\s+|[-*+]\s+|>\s?)", "", plain, flags=re.M)   # headings, bullets, quotes
    plain = re.sub(r"[*_`]{1,3}", "", plain)
    flat = " ".join(plain.split())
    notice, _ = find_notice(flat)
    date = meta.get("date") or (DATE_RE.search(plain).group(1) if DATE_RE.search(plain) else "")
    agency = meta.get("agency") or (agency_for_url(url) if url else SITE_NAMES.get(site.strip().lower(), site.strip()))
    if not agency and re.search(r"Student and Exchange Visitor Program|\bSEVP\b", flat[:3000]):
        agency = AGENCIES[2][1]
    elif not agency and "USCIS" in flat[:3000]:
        agency = AGENCIES[1][1]
    return [plain], {"title": title.strip(), "agency": agency, "url": url, "date": date, "notice": notice}


def read_document(path: Path) -> tuple[list[str], dict[str, str]]:
    return read_pdf(path) if path.suffix.lower() == ".pdf" else read_text_document(path)


def split_passages(pages: list[str]) -> list[str]:
    """About CHUNK_CHARS each, cut between sentences, with a small overlap."""
    text = " ".join(" ".join(pages).split())
    sentences = re.split(r"(?<=[.;:?!\]])\s+(?=[A-Z0-9(\[])", text)
    passages, current = [], ""
    for s in sentences:
        if current and len(current) + len(s) > CHUNK_CHARS:
            passages.append(current.strip())
            current = current[-OVERLAP_CHARS:].split(" ", 1)[-1] + " "
        current += s + " "
    if current.strip():
        passages.append(current.strip())
    return passages


# ---------------------------------------------------------------- sources.csv
SOURCE_COLS = ["file", "title", "agency", "url", "date", "notice", "checked_by"]


def load_sources(folder: Path) -> dict[str, dict[str, str]]:
    path = folder / SOURCES_FILE
    if not path.exists():
        return {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        return {r["file"]: {k: (r.get(k) or "").strip() for k in SOURCE_COLS} for r in csv.DictReader(f) if r.get("file")}


def save_sources(folder: Path, sources: dict[str, dict[str, str]]) -> None:
    with (folder / SOURCES_FILE).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=SOURCE_COLS)
        writer.writeheader()
        for row in sources.values():
            writer.writerow({k: row.get(k, "") for k in SOURCE_COLS})


# ---------------------------------------------------------------- the words sent to the model (prompts.py)
GLOSSARY_ON = True     # add the rules' words to students' questions (GLOSSARY in prompts.py) before searching


def glossary(question: str) -> tuple[str, list[str]]:
    """Extra search terms and hints for the model, for the student's wording."""
    if not GLOSSARY_ON:
        return "", []
    found = [(terms, hint) for pattern, terms, hint in GLOSSARY if re.search(pattern, question, re.I)]
    return " ".join(t for t, _ in found), [h for _, h in found if h]



# ---------------------------------------------------------------- keyword search (BM25), numpy only
STOP_WORDS = set("""a an and are as at be by can do does for from has have how i if in is it its my of on or so
that the their there this to was what when where which who will with you your""".split())
TOKEN_RE = re.compile(r"[a-z0-9]+(?:[-.][a-z0-9]+)*")


def tokenize(text: str) -> list[str]:
    """Lowercase words; keeps form numbers and citations whole ("i-983", "214.2"), and adds the parts of
    hyphenated words too, so "cap gap" still matches "cap-gap"."""
    out = []
    for t in TOKEN_RE.findall(text.lower()):
        out += [t] + (t.split("-") if "-" in t else [])
    return [t for t in out if t not in STOP_WORDS]


class BM25:
    """Classic Okapi BM25 over the passages, precomputed as one weight matrix (passages x words)."""

    def __init__(self, docs: list[str], k1: float = 1.5, b: float = 0.75):
        tokens = [tokenize(d) for d in docs]
        self.vocab: dict[str, int] = {}
        for toks in tokens:
            for t in toks:
                self.vocab.setdefault(t, len(self.vocab))
        tf = np.zeros((len(docs), max(1, len(self.vocab))), dtype=np.float32)
        for row, toks in enumerate(tokens):
            for t in toks:
                tf[row, self.vocab[t]] += 1
        n = len(docs)
        df = (tf > 0).sum(axis=0)
        idf = np.log(1 + (n - df + 0.5) / (df + 0.5))
        length = tf.sum(axis=1)
        norm = k1 * (1 - b + b * length / max(1.0, float(length.mean())))
        self.weights = (idf * tf * (k1 + 1) / (tf + norm[:, None])).astype(np.float32)

    def scores(self, query: str) -> np.ndarray:
        ids = [self.vocab[t] for t in set(tokenize(query)) if t in self.vocab]
        if not ids:
            return np.zeros(self.weights.shape[0], dtype=np.float32)
        return self.weights[:, ids].sum(axis=1)


def rrf(scores: np.ndarray, only_positive: bool = False) -> np.ndarray:
    """Reciprocal rank fusion: 1 / (RRF_K + rank). Lets two differently scaled scores be added."""
    ranks = np.empty(len(scores), dtype=np.float32)
    ranks[np.argsort(-scores)] = np.arange(1, len(scores) + 1)
    out = 1.0 / (RRF_K + ranks)
    return np.where(scores > 0, out, 0.0) if only_positive else out


def rule_checks(answer: str, n_passages: int = TOP_K) -> dict[str, bool]:
    """What code can check about an answer (same checks as the notebook)."""
    cited = {int(x) for x in CITE_RE.findall(answer)}
    opening = re.sub(r"^\W*(policy\W*)?", "", answer.strip(), flags=re.I)   # skip a leading "**Policy:**"
    return {"declined": opening.startswith(NOT_IN_DOCUMENT),
            "said_no": bool(re.match(r"no,? i (can.t|cannot)", opening.replace("’", "'"), re.I)),
            "asks_personal_info": bool(PERSONAL_INFO_RE.search(answer)),
            "mentions_dso": bool(re.search(r"\bDSO\b|designated school official|international student office", answer, re.I)),
            "cites_passages": bool(cited) and cited <= set(range(1, n_passages + 1))}


@dataclass
class Hit:
    rank: int
    similarity: float
    file: str
    text: str
    title: str
    agency: str
    url: str
    date: str
    notice: str


# ---------------------------------------------------------------- the system
class Compass:
    def __init__(self, folder: Path | None = None):
        from openai import OpenAI

        self.folder = folder or app_folder()
        drop_broken_cert_settings()
        if not load_api_key(self.folder):
            raise RuntimeError("No OpenAI API key.")
        self.client = OpenAI()
        self.usage: dict[str, dict[str, int]] = {}   # tokens used per model, for cost comparisons
        self._cross = None
        self.prompt = PROMPT
        self.pdfs = list_documents(self.folder)   # PDFs, Markdown and text files
        if not self.pdfs:
            raise FileNotFoundError(f"No documents found in {documents_folder(self.folder)}. Put the F-1 "
                                    f"documents (PDF, .md or .txt files) in the {DOCS_FOLDER} folder.")
        self._build_index()

    # -- index: passages + vectors, kept per PDF so only new or changed PDFs are processed
    def _build_index(self) -> None:
        path = self.folder / INDEX_FILE
        stored: dict[str, dict] = {}
        if path.exists():
            try:
                data = np.load(path, allow_pickle=False)
                meta = json.loads(str(data["meta"]))
                if meta.get("model") == EMBED_MODEL:
                    vecs = data["vectors"]
                    for key, info in meta["files"].items():
                        stored[key] = {"passages": info["passages"], "vectors": vecs[info["start"]:info["end"]]}
            except Exception:  # unreadable or old index: rebuild it
                stored = {}

        sources = load_sources(self.folder)
        changed = added = False
        files: dict[str, dict] = {}
        for pdf in self.pdfs:
            key = f"{pdf.name}:{pdf.stat().st_size}"
            if key in stored and pdf.name in sources:
                files[key] = stored[key]
                continue
            pages, found = read_document(pdf)
            if pdf.name not in sources:            # never overwrite the team's corrections
                sources[pdf.name] = {"file": pdf.name, **found, "checked_by": ""}
                added = True
            if key not in stored:
                passages = split_passages(pages)
                title = sources[pdf.name]["title"]
                files[key] = {"passages": passages, "vectors": self._embed([f"{title}\n{p}" for p in passages])}
                changed = True
            else:
                files[key] = stored[key]
        if added:
            save_sources(self.folder, sources)
        self.sources = sources

        if changed or set(files) != set(stored):
            vecs, meta, start = [], {"model": EMBED_MODEL, "files": {}}, 0
            for key, f in files.items():
                end = start + len(f["passages"])
                meta["files"][key] = {"passages": f["passages"], "start": start, "end": end}
                vecs.append(np.asarray(f["vectors"], dtype=np.float32))
                start = end
            np.savez_compressed(path, vectors=np.vstack(vecs), meta=np.array(json.dumps(meta)))

        self.passages: list[tuple[str, str]] = []   # (file name, text)
        vectors = []
        for key, f in files.items():
            name = key.rsplit(":", 1)[0]
            self.passages += [(name, p) for p in f["passages"]]
            vectors.append(np.asarray(f["vectors"], dtype=np.float32))
        matrix = np.vstack(vectors)
        self.matrix = matrix / np.linalg.norm(matrix, axis=1, keepdims=True)
        self.bm25 = BM25([self._titled(i) for i in range(len(self.passages))])
        self.first_passage: dict[str, int] = {}
        for i, (name, _) in enumerate(self.passages):
            self.first_passage.setdefault(name, i)

    def _titled(self, i: int) -> str:
        """A passage with its document title in front, the same text that was embedded."""
        name, text = self.passages[i]
        return f"{self.sources.get(name, {}).get('title') or name}\n{text}"

    def _count(self, model: str, usage, output: bool = True) -> None:
        if usage is None:
            return
        row = self.usage.setdefault(model, {"input": 0, "cached": 0, "output": 0, "calls": 0})
        row["input"] += getattr(usage, "prompt_tokens", 0) or 0
        details = getattr(usage, "prompt_tokens_details", None)
        row["cached"] += (getattr(details, "cached_tokens", 0) or 0) if details else 0
        row["output"] += (getattr(usage, "completion_tokens", 0) or 0) if output else 0
        row["calls"] += 1

    def _embed(self, texts: list[str]) -> np.ndarray:
        out = []
        for i in range(0, len(texts), 100):
            resp = self.client.embeddings.create(model=EMBED_MODEL, input=texts[i:i + 100])
            self._count(EMBED_MODEL, resp.usage, output=False)
            out += [d.embedding for d in resp.data]
        return np.asarray(out, dtype=np.float32)

    # -- the RAG steps
    def documents(self) -> list[dict[str, str]]:
        return [self.sources.get(p.name, {"file": p.name, "title": p.stem, "agency": ""}) for p in self.pdfs]

    def condense(self, question: str, history: list[tuple[str, str]]) -> str:
        """Turn a follow-up ("and for STEM OPT?") into a standalone question before searching."""
        if not history:
            return question
        lines = "\n".join(f"{'Student' if r == 'user' else 'F-1 Compass'}: {t[:600]}" for r, t in history[-6:])
        text = self._complete([{"role": "user", "content": CONDENSE.format(history=lines, question=question)}])
        return text.strip() or question

    def retrieve(self, question: str, k: int = TOP_K, mode: str | None = None) -> list[Hit]:
        return self.search(question, k, mode)[1]

    def search(self, question: str, k: int = TOP_K, mode: str | None = None) -> tuple[str, list[Hit]]:
        """The kind of question (one of SCOPES; always "f1" unless mode is "gate") and the k best passages.
        mode is one of the RETRIEVAL options; similarity is always the embedding score, so the app's weak-match
        warning (LOW_MATCH) means the same thing in every mode."""
        mode = mode or RETRIEVAL
        scope = "f1"
        extra, _ = glossary(question)
        query = f"{question} ({extra})" if extra else question      # the student's words plus the rules' words
        q = self._embed([query])[0]
        scores = self.matrix @ (q / np.linalg.norm(q))
        if mode == "embed":
            order = list(np.argsort(-scores)[:k])
        else:
            fused = rrf(scores) + rrf(self.bm25.scores(query), only_positive=True)
            order = list(np.argsort(-fused)[:CANDIDATES if mode in ("rerank", "cross", "gate") else k])
            if mode in ("rerank", "gate"):
                rated = f"{question}\n(Related rule terms, only for rating passages: {extra})" if extra else question
                order, kind = self._llm_rerank(rated, order, gate=mode == "gate")
                order = order[:k]
                scope = kind if mode == "gate" else "f1"
            elif mode == "cross":
                order = self._cross_rerank(question, order)[:k]
            elif mode != "hybrid":
                raise ValueError(f"Unknown retrieval mode: {mode}")
        if STATUS_NOTES:                           # documents with a notice: always include their opening passage
            for name, src in self.sources.items():
                i = self.first_passage.get(name)
                if src.get("notice") and i is not None and i not in order:
                    order.append(i)
        hits = []
        for rank, i in enumerate(order, 1):
            name, text = self.passages[i]
            src = self.sources.get(name, {})
            if rank > k:                           # a status note, not a search result
                text = ("STATUS NOTE: included with every question so you know which guidance is blocked, vacated "
                        "or out of date. Use it whenever the question touches recent changes or this guidance.\n" + text)
            hits.append(Hit(rank, round(float(scores[i]), 3), name, text, src.get("title") or name,
                            src.get("agency", ""), src.get("url", ""), src.get("date", ""), src.get("notice", "")))
        return scope, hits

    def _llm_rerank(self, question: str, order: list[int], gate: bool = False) -> tuple[list[int], str]:
        """LLM_MODEL scores each candidate 0-10 (ties keep the hybrid order) and, with gate, names the kind of
        question. On a bad reply: the hybrid order, and "f1" so the question is still answered."""
        listing = "\n\n".join(f"[{n}] {self._titled(i)}" for n, i in enumerate(order, 1))
        reply = self._complete([{"role": "user", "content": (RERANK_GATE if gate else RERANK).format(
            question=question, passages=listing, n=len(order))}])
        try:
            data = json.loads(re.search(r"\{.*\}", reply, re.S).group(0))
            kind = data.get("kind", "f1") if data.get("kind") in SCOPES else "f1"
            marks = [float(x) for x in data["scores"]]
            if len(marks) != len(order):
                raise ValueError("wrong number of scores")
        except (AttributeError, ValueError, KeyError, TypeError):
            return order, "f1"
        return [i for _, _, i in sorted(zip([-m for m in marks], range(len(order)), order))], kind

    def _cross_rerank(self, question: str, order: list[int]) -> list[int]:
        if self._cross is None:
            try:
                from sentence_transformers import CrossEncoder
            except ImportError as err:
                raise RuntimeError("The cross-encoder needs the sentence-transformers package "
                                   "(pip install sentence-transformers).") from err
            self._cross = CrossEncoder(CROSS_MODEL)
        marks = self._cross.predict([(question, self._titled(i)) for i in order])
        return [order[j] for j in np.argsort(-np.asarray(marks), kind="stable")]

    def answer(self, question: str, hits: list[Hit], scope: str = "f1") -> str:
        """The whole answer at once (evaluate.py); the app streams it with stream_answer."""
        if scope == "other":
            return NOT_IN_DOCUMENT
        return self._complete(self._answer_messages(question, hits, scope))

    def _answer_messages(self, question: str, hits: list[Hit], scope: str = "f1") -> list[dict]:
        _, hints = glossary(question)
        terms = ("\n\nTerms: " + " ".join(hints)) if hints and scope == "f1" else ""
        return [{"role": "system", "content": ACT_RULES if scope == "act" else PROMPTS[self.prompt]},
                {"role": "user", "content": f"Passages:\n{self.passages_for_model(hits)}{terms}\n\nQuestion: {question}"}]

    @staticmethod
    def passages_for_model(hits: list[Hit]) -> str:
        blocks = []
        for h in hits:
            head = f'[{h.rank}] Source: {h.agency or "unknown agency"}, "{h.title}"'
            head += f", as of {h.date}" if h.date else ""
            head += f"\nNOTICE about this source: {h.notice}" if h.notice else ""
            blocks.append(f"{head}\n{h.text}")
        return "\n\n".join(blocks)

    def stream_answer(self, question: str, hits: list[Hit], scope: str = "f1") -> Iterator[str]:
        if scope == "other":                       # outside F-1 rules: decline without asking the model
            yield NOT_IN_DOCUMENT
            return
        for chunk in self._create(self._answer_messages(question, hits, scope), stream=True):
            if getattr(chunk, "usage", None):
                self._count(LLM_MODEL, chunk.usage)
            if chunk.choices and (delta := chunk.choices[0].delta.content):
                yield delta

    def _complete(self, messages: list[dict]) -> str:
        resp = self._create(messages)
        self._count(LLM_MODEL, resp.usage)
        return resp.choices[0].message.content or ""

    def _create(self, messages: list[dict], stream: bool = False):
        """temperature=0 like the notebook; some newer models only accept their default, so retry without it."""
        import openai
        extra = {"stream": True, "stream_options": {"include_usage": True}} if stream else {}
        try:
            return self.client.chat.completions.create(model=LLM_MODEL, messages=messages, temperature=0, **extra)
        except openai.BadRequestError as err:
            if "temperature" not in str(err):
                raise
            return self.client.chat.completions.create(model=LLM_MODEL, messages=messages, **extra)


def as_dict(hit: Hit) -> dict:
    return asdict(hit)
