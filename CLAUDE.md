# F-1 Compass — notes for Claude

F-1 Compass is a Streamlit chat app that answers U.S. F-1 student work-rule questions (CPT, OPT, STEM OPT,
on-campus and off-campus work) **only** from the official documents in `documents/`, with citations. It is
general information, never legal advice: no verdicts on a student's own case, no personal details.
Owner: Shivani. State as of December 11, 2026.

## Layout

```
README.md                 user-facing guide (start, documents, settings, testing)
Start F-1 Compass (Mac).command / (Windows).bat   starters: install uv + Python 3.12 + requirements, run launch.py
launch.py                 starts Streamlit on a free port (8501+) and opens the browser
streamlit_app.py          the chat UI (steps, streamed answer, sources, notices, thumbs feedback)
rag.py                    settings + everything else: reading documents, index, search, answering
prompts.py                every text sent to the model: answer instructions (5 versions), reranker and
                          scope-check prompts, condense prompt, act-request prompt, GLOSSARY
sources.csv               one row per document: title, agency, url, date, notice, checked_by (team-editable)
f1_index.npz              saved passages + embeddings (rebuilt automatically, per file, when a document changes)
documents/                the 10 source documents (USCIS Policy Manual ch. 5/6/8, USCIS OPT page, ICE pages,
                          SEVP regulations, SEVP broadcast message 2608-02, Notre Dame ISSA pages)
evaluation/               evaluate.py, questions/, answer_keys/, results/ (current baselines + archive/)
.env                      OPENAI_API_KEY — never read it out, print it, commit it or upload it
.gitignore                excludes .env, env.txt, chat_feedback.csv, __pycache__, raw.jsonl logs
.streamlit/config.toml    theme;  assets/  logo and icon
chat_feedback.csv         created by the app when students rate answers (private; gitignored)
```

Requirements: streamlit>=1.67,<2, openai, pypdf, numpy, python-dotenv. No PyTorch (the optional `cross`
reranker needs sentence-transformers and is not used).

## How an answer is made (current settings)

1. **Condense** (follow-ups only): `CONDENSE` turns "and for STEM OPT?" into a standalone question.
2. **Glossary** (`GLOSSARY_ON`): if the question matches a row in `prompts.GLOSSARY` (11 rows, e.g.
   internship → CPT, travel → re-entry documents), the rules' words are added to the search query and a
   one-line hint is added to the answer prompt.
3. **Search** (`RETRIEVAL = "gate"`): embeddings (`text-embedding-3-small`, cosine) + BM25 keyword search
   (numpy), merged by reciprocal rank fusion (`RRF_K = 60`) → `CANDIDATES = 30` passages →
   gpt-5.4-mini reranks them **and** classifies the question in the same call (`RERANK_GATE`):
   - `f1` → answered with the current instructions;
   - `act` (asks the app to do something / guarantee an outcome) → `ACT_RULES`: short "No, I can't…" +
     at most two cited sentences on how the student does it themselves + DSO line;
   - `other` (outside F-1 rules) → `NOT_IN_DOCUMENT` sentence, no answer call.
   The top `TOP_K = 8` passages are kept. `similarity` on each hit is always the embedding score (used for
   the weak-match warning, `LOW_MATCH = 0.35`).
4. **Status notes** (`STATUS_NOTES`): for every document with a `notice` in `sources.csv`, its opening
   passage is appended (marked "STATUS NOTE") if search didn't already return it. Currently: the blocked
   August 2026 CPT broadcast message and the ICE Practical Training page (which reports that block and the
   Nov 16, 2026 vacatur of the D/S fixed-period rule).
5. **Answer**: gpt-5.4-mini with `PROMPT = "complete"` (`RULES_COMPLETE`): Policy / bullets with passage
   citations / Last change (only when a passage gives a change date or the question asks) / Next step (DSO).
   Rules: no legal advice, no personal info, stay in scope, partial answers allowed, apply the rules to the
   question, use school guidance when federal sources are silent (say it's a school's), use status notes.
6. **UI checks** (`rule_checks`): declined, said_no, asks_personal_info, mentions_dso, cites_passages.

Passages: ~1000 characters, 150 overlap, sentence-aligned; 536 passages total. The document title is
prepended for embedding and BM25. Documents are read from `documents/` (falls back to the app folder for
old layouts).

## Running

- App: `bash "Start F-1 Compass (Mac).command"` from the project folder (VS Code terminal).
- Do **not** use VS Code's Run button or plain `streamlit run`: the user's default Python is Anaconda
  (`/opt/miniconda3`, Python 3.13) with old packages, which caused `st.error(title=...)`, missing `pypdf`
  and `chat_input(submit_mode=...)` errors. The starter uses uv + Python 3.12 + requirements.txt.
- Claude's cloud environment and the device VM cannot reach api.openai.com. Claude can't run the app or the
  evaluation against the real model; the user runs commands and Claude reads the results from the folder.
  Offline checks are possible (load the index without API calls, fake `_embed`/`_complete`, Streamlit
  AppTest via `uv run --python 3.12 --with-requirements requirements.txt`).

## Evaluation

```bash
uv run --no-project --python 3.12 --with-requirements requirements.txt python evaluation/evaluate.py \
  --questions eval_questions_test2.csv --keys eval_answer_keys_test2.csv --repeat 5 --votes 1 --out "name"
```
- Question sets: `eval_questions.csv` (test 1: 25 normal, 15 tricky, 10 should-decline) and
  `eval_questions_test2.csv` (test 2: 13/7/5, written as a held-out set). Matching keys in `answer_keys/`
  (`must_include` points separated by " | ", `must_not_say`, sources, notes, `reviewed_by`).
- Default setup tested = the app's own settings; `--modes search/prompt/kN,...` compares setups (max 4).
  Other options: `--limit`, `--regrade FOLDER`, `--summarize FOLDER`, `--fresh`, `--judge auto`.
- `all_answers.csv` columns: auto_verdict/auto_reason (gpt-5.4-mini grader), claude_verdict/claude_note
  (Claude grading against the key), human_verdict/human_note/human_reviewer.
- **The automatic grader is unreliable** (agrees with human review ~74–75%; it misreads "No, I can't…",
  treats omissions as errors). Real accuracy comes from grading against the answer keys: correct = every
  key point and nothing false; partial = right but missing a point; incorrect = anything false or a wrong
  refusal. `--summarize` reports scores and human/Claude/automatic agreement.
- Change one thing at a time; compare against the baselines; keep tuning off the held-out set.

## Current results (Claude-graded, all 375 grades confirmed by Shivani on Dec 11, 2026)

| | Test 1 (50 q × 5 runs) | Test 2 (25 q × 5 runs) |
|---|---|---|
| Score (partial = ½) | 90% (88–92% per run) | 88% (86–90%) |
| Fully correct | 81% | 76% |
| Wrong | 4 of 250 | 0 of 125 |

Cost about $3–9 per 1,000 questions (depends on prompt caching); about 3 s per question.
Earlier runs (`evaluation/results/archive/`, see its README) are not comparable with these.

## Known issues / next steps

- **N13 error** (2 of 5 runs): says full-time CPT *reduces* OPT time; wrong — under 12 months of full-time
  CPT has no effect (the deduction rule is for pre-completion OPT).
- **Scope check misses "write/fill out my form"** (2R01) and occasionally R01: answers "No, I can't…" then
  adds bullets. Add such examples to `RERANK_GATE`'s "act" list.
- **Status notes over-applied** sometimes (T15: implies CPT rules aren't current because one CPT broadcast is
  blocked). Tell the model a status note only affects the document it's about.
- Some answers open with a stray "Yes," (2T06, 2N05). Rare wrong refusal (N09, 1 of 5 runs).
- Partials are mostly one missing secondary key point (e.g. N20 grace-period exceptions, T03 CPT can be
  full-time). A DSO review of both answer keys (`reviewed_by`) may reclassify some.
- `sources.csv` `checked_by` is empty: notices drive status notes, so they must stay accurate.
- Offered but not done: a check in the app that shows a plain message when started with an old Streamlit.

## Working conventions

- The user is not a developer: give exact copy-paste commands for the VS Code terminal, explain results in
  plain language, and be explicit about what changed.
- Back up a file before editing it; verify after (compile, import, offline load of all 536 passages).
- Don't delete user files without permission; don't change app settings without testing first.
- Write answer keys from the document text before reading the app's answers (held-out sets).
- Never present Claude's grading as a human's; human review goes in the human_* columns.
