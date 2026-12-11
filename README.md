# F-1 Compass

F-1 Compass is a chat assistant that answers questions about **U.S. F-1 student work rules** (CPT, OPT,
the STEM OPT extension, on-campus and off-campus work) using **only** a set of official documents, and
cites the source for every statement.

> [!IMPORTANT]
> F-1 Compass gives general information, not legal advice. It never decides a student's own case and
> never asks for personal details. Students should confirm anything about their situation with their
> school's Designated School Official (DSO). The answers are only as current as the documents in
> `documents/` (current as of November 2026).

## What it does

- **Answers from official sources only.** Every factual sentence cites a numbered passage, and each answer
  ends with the official pages it used, with links.
- **A consistent answer format:** **Policy** (the direct answer and the rules that apply), **Last change**
  (only when a source gives a date or the question asks about recent changes), **Next step** (what to
  confirm with the DSO) and **Sources**.
- **Handles rumors and trick questions.** Corrects false premises ("I heard CPT was eliminated") and says
  plainly which part of a question the sources don't cover, instead of guessing.
- **Knows what's no longer in effect.** Notices in `sources.csv` (for example, guidance blocked by a court,
  or a rule that was vacated) are given to the model with every question.
- **Declines what it shouldn't do.** Off-topic questions (job hunting, H-1B sponsorship, other countries'
  visas) get "I can't answer that from the F-1 Compass documents." Requests to act for the student (file a
  form, check a case, log into a portal) get a short "No, I can't…" and, where the documents say how, how
  the student can do it themselves.
- **Follow-up questions** ("and for STEM OPT?") are understood in context.

## How it works

```mermaid
flowchart LR
    Q[Student question] --> C[Rewrite follow-ups as standalone questions]
    C --> G[Glossary adds the rules' words, e.g. internship to CPT]
    G --> S[Hybrid search: embeddings + BM25 keywords, 30 candidates]
    S --> R[gpt-5.4-mini reranks passages and classifies the question]
    R -->|outside F-1 rules| D[Decline sentence]
    R -->|asks the app to act| A[Short no, plus how to do it yourself]
    R -->|F-1 question| P[Top 8 passages + status notes]
    P --> M[gpt-5.4-mini writes the cited answer]
```

1. **Documents** in `documents/` (PDF, Markdown or text) are split into ~1,000-character passages
   (536 in total), embedded with OpenAI `text-embedding-3-small`, and saved in `f1_index.npz`. Only new or
   changed documents are re-embedded.
2. **Search** combines embedding similarity with BM25 keyword search (pure numpy) by reciprocal rank
   fusion, so exact terms like "I-983" or "90 days" are found as well as meaning.
3. **One reranking call** to `gpt-5.4-mini` scores the 30 candidates and sorts the question into: an F-1
   question, a request to act, or out of scope.
4. **Status notes:** the opening passage of every document with a notice in `sources.csv` is always added.
5. **The answer** is streamed by `gpt-5.4-mini` under the instructions in `prompts.py`.

The only dependencies are `streamlit`, `openai`, `pypdf`, `numpy` and `python-dotenv` (no PyTorch, no
vector database).

## Results

Tested on two question sets, each run 5 times, graded against written answer keys
(correct = every key point and nothing false; partial = right but missing a point). The grades were
produced by Claude and reviewed and confirmed by a human reviewer (December 11, 2026).

| | Test 1: 50 questions × 5 runs | Test 2: 25 new questions × 5 runs (held out) |
|---|---|---|
| Score (partial = ½) | **90%** (88–92% per run) | **88%** (86–90% per run) |
| Fully correct | 81% | 76% |
| Wrong answers | 4 of 250 (1.6%) | 0 of 125 |
| Should-decline questions fully correct | 50 of 50 | 20 of 25 (the other 5 said no but added unneeded detail) |

About 3 seconds and $3–9 per 1,000 questions (depending on OpenAI prompt caching). Details are in
[Evaluation](#evaluation).

## Quick start (no coding needed)

1. Download or clone this repository and put the folder somewhere **outside** iCloud Drive, Dropbox or
   OneDrive (synced folders can hide files from the app).
2. Double-click the starter:
   - **Mac:** `Start F-1 Compass (Mac).command`
   - **Windows:** `Start F-1 Compass (Windows).bat`
3. The first time, it installs what it needs (1–2 minutes): [uv](https://docs.astral.sh/uv/), Python 3.12
   and the five packages, all in uv's own cache. The app then opens in your browser and asks once for an
   **OpenAI API key** (platform.openai.com → API keys).

Keep the window open while you use the app; close it or press Ctrl+C to stop.

<details>
<summary>If your computer blocks the starter</summary>

- **Mac, "can't be opened" / "Apple could not verify":** right-click the file → **Open** → **Open**. On
  newer macOS: System Settings → Privacy & Security → **Open Anyway**.
- **Mac, "permission denied":** open Terminal, type `bash ` (with a space), drag the `.command` file into
  the window, press Enter.
- **Windows, "Windows protected your PC":** **More info** → **Run anyway**.
- **From a terminal** (for example VS Code's, opened in the project folder), quotes included:
  `bash "Start F-1 Compass (Mac).command"`, or on Windows `"Start F-1 Compass (Windows).bat"`.
</details>

## Install and run (developers)

**Requirements:** Python 3.10–3.13 (3.12 recommended) and an OpenAI API key with access to `gpt-5.4-mini`
and `text-embedding-3-small`.

```bash
git clone https://github.com/<your-username>/<this-repo>.git
cd <this-repo>
```

**Set the API key** in a `.env` file in the project folder (it is git-ignored), or enter it in the app the
first time:

```bash
echo "OPENAI_API_KEY=sk-..." > .env
```

**Run with uv** (recommended: an isolated Python 3.12 with the right package versions):

```bash
uv run --no-project --python 3.12 --with-requirements requirements.txt python launch.py
```

**Or with a virtual environment and pip:**

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python launch.py                      # or: streamlit run streamlit_app.py
```

`launch.py` starts Streamlit on port 8501 (or the next free port) and opens the browser.

> [!WARNING]
> Run the app with the packages from `requirements.txt`. An older Streamlit (for example one that came with
> Anaconda) fails with errors such as `unexpected keyword argument 'submit_mode'` or `'title'`.

### Deploy on Streamlit Community Cloud

1. Push the repository to GitHub (check that `.env` is **not** included).
2. At [share.streamlit.io](https://share.streamlit.io), create an app from the repository with main file
   `streamlit_app.py`.
3. In the app's **Settings → Secrets**, add `OPENAI_API_KEY = "sk-..."`.

## Documents and sources

Every PDF, Markdown or text file directly in `documents/` is searched. To add one, drop it in the folder
and refresh the app.

- **Official web page:** browser → Print → Save as PDF. The title and address printed on each page let the
  app cite and link it.
- **Markdown notes:** start with a `# Title` line and include `Source: https://...`; optionally
  `Last updated: Month D, YYYY`.

The first time it reads a document, the app adds a row to **`sources.csv`**: title, agency, link, date,
and a **notice** if the document is not in effect (for example, enjoined by a court). Review each row, fix
anything wrong, and put the reviewer's name in `checked_by`. Notices become status notes the model sees with
every question, so keep them accurate and short.

## Configuration

Settings are at the top of `rag.py`; everything sent to the model is in `prompts.py`.

| Setting | Current | What it does |
|---|---|---|
| `PROMPT` | `"complete"` | which answer instructions to use (`PROMPTS` in `prompts.py` holds all 5 versions tested) |
| `RETRIEVAL` | `"gate"` | `embed`, `hybrid`, `rerank`, `gate` (rerank + scope check), or `cross` (local cross-encoder; needs `sentence-transformers`) |
| `TOP_K` | `8` | passages given to the model |
| `CANDIDATES` | `30` | passages the reranker scores |
| `STATUS_NOTES` | `True` | always include documents that have a notice in `sources.csv` |
| `GLOSSARY_ON` | `True` | add the rules' words to students' questions before searching (`GLOSSARY` in `prompts.py`) |
| `LLM_MODEL` / `EMBED_MODEL` | `gpt-5.4-mini` / `text-embedding-3-small` | OpenAI models |

Changing `EMBED_MODEL` rebuilds the index. Test any change (below) before keeping it.

## Evaluation

The `evaluation/` folder has everything needed to measure accuracy:

```
evaluation/
├── evaluate.py
├── questions/      eval_questions.csv (test 1: 25 normal, 15 tricky, 10 should-decline)
│                   eval_questions_test2.csv (test 2: 13 / 7 / 5, held out)
├── answer_keys/    one row per question: points a correct answer must include, statements that make it
│                   wrong, sources, notes, reviewed_by
└── results/        one folder per test run; archive/ holds earlier experiments
```

### Run a test

Run these from the project folder. Each one sends real questions to OpenAI using the key in `.env`.

```bash
# Quick trial: first 5 questions, once (about 1 minute)
uv run --no-project --python 3.12 --with-requirements requirements.txt python evaluation/evaluate.py --limit 5 --out "trial"

# Test 1, the app's current settings, 5 runs (about 20 minutes, about $2-3)
uv run --no-project --python 3.12 --with-requirements requirements.txt python evaluation/evaluate.py --repeat 5 --votes 1 --out "test1 5 runs"

# Test 2 (about 10 minutes, about $1.50)
uv run --no-project --python 3.12 --with-requirements requirements.txt python evaluation/evaluate.py \
  --questions eval_questions_test2.csv --keys eval_answer_keys_test2.csv --repeat 5 --votes 1 --out "test2 5 runs"
```

If a run stops, run the same command again: it continues where it left off (`--fresh` starts over).

Other options (see the top of `evaluation/evaluate.py`):

| Option | What it does |
|---|---|
| `--modes rerank/careful/k8,gate/complete/k8` | compare up to 4 setups side by side (search mode / instructions / passages) |
| `--regrade "folder"` | grade an earlier run's answers again, without new answers |
| `--summarize "folder"` | report human, Claude and automatic grades and how often they agree |
| `--judge auto` / `--votes 3` | the automatic grading model (strongest your key can use) and votes per answer |

### Outputs

Each results folder contains:
- `all_answers.csv`: one row per run and question, with the full answer, sources, time, cost and three
  kinds of grade: `auto_verdict` (automatic grader), `claude_verdict` / `claude_note`, and
  `human_verdict` / `human_note` / `human_reviewer`;
- `summary_all_runs.md` (automatic grades per run) and, after grading, `summary_review.md`;
- `run_1/` … `run_5/` with the raw log of each run.

### How to grade

The automatic grader (`gpt-5.4-mini`) is **only a rough guide**: it agreed with human review on only 74–75%
of answers (it misreads "No, I can't…" answers and counts missing details as errors). For real accuracy,
grade each answer against its row in `evaluation/answer_keys/`:

- **correct**: every required point and nothing false;
- **partial**: right, but missing a required point;
- **incorrect**: anything false, a "must not say" statement, or a wrong refusal.

Fill in the `human_*` columns, then:

```bash
uv run --no-project --python 3.12 --with-requirements requirements.txt python evaluation/evaluate.py --summarize "test2 5 runs"
```

Good practice: change one setting at a time, compare against the current baselines in
`evaluation/results/`, and write answer keys for new questions **before** reading the app's answers.

## Project structure

```
├── streamlit_app.py      chat interface
├── rag.py                document reading, index, hybrid search, reranking, answering; settings
├── prompts.py            answer instructions, reranker and scope-check prompts, glossary
├── launch.py             starts the app and opens the browser
├── Start F-1 Compass (Mac).command / (Windows).bat
├── requirements.txt
├── sources.csv           document metadata and notices (team-editable)
├── f1_index.npz          saved passages and embeddings (rebuilt automatically)
├── documents/            the official pages the app answers from
├── evaluation/           test questions, answer keys, results, evaluate.py
├── assets/               logo and icon
├── .streamlit/           theme
└── CLAUDE.md             technical notes for AI-assisted development
```

## Limitations

- Answers can only be as complete and current as the documents. Immigration rules and guidance change;
  refresh the documents and their notices regularly.
- About 1 in 5 answers is partial (correct but missing a secondary detail). Known issues are listed in
  `CLAUDE.md`, for example an occasional mix-up of the full-time CPT and pre-completion OPT rules.
- The answer keys have not yet been reviewed by a DSO.
- The `documents/` folder includes one university's (Notre Dame) international office pages as school
  guidance. Check that you may redistribute any third-party document before publishing the repository.

## Privacy and security

- The OpenAI key lives in `.env` (or Streamlit secrets) and is excluded by `.gitignore`. Never commit it.
- The app doesn't ask for personal details. Thumbs-up/down ratings are saved locally to `chat_feedback.csv`
  (also git-ignored).
- Questions are sent to OpenAI's API to be answered.
