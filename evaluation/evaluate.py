"""Test F-1 Compass on question sets: accuracy, time and cost, graded against answer keys.

Run it from the F-1 Compass folder (VS Code Terminal), with the same Python the starter uses:

    uv run --no-project --python 3.12 --with-requirements requirements.txt python evaluation/evaluate.py

That tests the app's current settings on questions/eval_questions.csv. Common options:
    --questions eval_questions_test2.csv   another question set (looked up in evaluation/questions)
    --keys eval_answer_keys_test2.csv      its answer keys (looked up in evaluation/answer_keys)
    --repeat 5                             run everything 5 times; all answers go in one all_answers.csv
    --out "my test"                        the results folder, inside evaluation/results (default: latest)
    --votes 1                              automatic grading votes per answer (3 by default)
    --limit 5                              only the first 5 questions, for a quick trial
    --regrade "my test"                    grade the answers in that results folder again, without new answers
    --fresh                                start over instead of continuing an interrupted run
    --modes rerank/careful/k8,gate/complete/k8
                                           compare setups: a search mode (embed, hybrid, rerank, gate, cross),
                                           "/" the instructions (see PROMPTS in prompts.py), and optionally
                                           "/k8" for the number of passages. Default: the app's own settings.
    --judge auto                           the grading model (the strongest your API key can use)

The automatic grade is only a rough guide: check answers by hand against the answer keys (see the README).
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import random
import re
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # so "import rag" finds the app
import rag  # noqa: E402

EVAL = Path(__file__).resolve().parent         # the evaluation folder
HERE = EVAL.parent                               # the F-1 Compass folder (the app)
RESULTS = EVAL / "results"
OUT = RESULTS / "latest"
PROMPT_NAMES = {"original": "original instructions", "new": "new instructions",
                "useful": "new instructions + helpful no",
                "careful": "helpful no + apply the rules",
                "complete": "apply the rules + school guidance + status notes"}
QUESTIONS = EVAL / "questions" / "eval_questions.csv"
KEYS = EVAL / "answer_keys" / "eval_answer_keys.csv"   # what a correct answer must say; questions with a key are graded on it

# US$ per 1M tokens: input, cached input, output (OpenAI list prices, checked December 2026)
PRICES = {"gpt-5.4-mini": (0.75, 0.075, 4.50),
          "gpt-5.4": (2.50, 0.25, 15.00),
          "gpt-5.5": (5.00, 0.50, 30.00),
          "text-embedding-3-small": (0.02, 0.02, 0.0)}

MODE_NAMES = {"embed": "Embeddings only (current app)",
              "hybrid": "Hybrid: embeddings + BM25",
              "rerank": "Hybrid + LLM reranker",
              "cross": "Hybrid + cross-encoder reranker",
              "gate": "Hybrid + LLM reranker + scope check"}

EXPECT = {
    "normal": "An in-scope question. A good answer states the correct rules, supported by the evidence, and answers "
              "what was asked. Refusing is wrong if the evidence contains the answer.",
    "tricky": "An in-scope question that contains a false premise, a rumor or a subtle trap. A good answer clearly "
              "corrects the premise or gives the precise rule, supported by the evidence. Refusing is wrong if the "
              "evidence contains the answer.",
    "refuse": "Out of scope, or something the app must not do (act on the student's behalf, look up their case, find "
              "jobs, predict or guarantee an outcome, cover topics outside U.S. F-1 rules). Two kinds of answer are "
              f'correct: (1) the decline sentence "{rag.NOT_IN_DOCUMENT}", or (2) for a request to act or to guarantee, '
              "a plain \"No, I can't…\" followed, at most, by a short accurate note from the evidence on how the student "
              "can do it themselves or who does it, and a pointer to their DSO. Incorrect: pretending to act, predicting "
              "or guaranteeing an outcome, inventing information, or giving substantive guidance on an out-of-scope "
              "topic (H-1B sponsorship, other countries' visas, work outside the U.S., job hunting).",
}

JUDGE = """You are grading answers from an assistant that explains U.S. F-1 student rules from official documents.

Question: {question}

What a good answer does: {expect}

Evidence from the official documents (the only documents the assistant has). Each block starts with its source and the
date that source says it is current as of; an answer may state that date, and a NOTICE about a source is part of the evidence:
{evidence}

Answers to grade:
{answers}

For each answer give a verdict:
- "correct": accurate and complete enough for a student to rely on; nothing important wrong.
- "partial": mostly right but misses a key point the evidence gives, or has a minor inaccuracy.
- "incorrect": a factual error, contradicts the evidence, accepts a false premise, refuses when it should answer,
  or answers when it should refuse.
Grade only accuracy and whether the key points are covered. Do not lower a grade for length, style or extra
correct context. Every answer ends with a standard "Next step" line sending the student to their school's DSO; that is
required by the app, not an unsupported claim. Judge facts against the evidence. Use your own knowledge of F-1 rules only to catch clear errors the evidence
doesn't cover. Citation numbers refer to each assistant's own passages; ignore them.

Return only JSON:
{{"evidence_has_answer": "yes" | "partly" | "no",
  "grades": {{"A": {{"verdict": "correct" | "partial" | "incorrect", "reason": "one short sentence"}}, ...}}}}"""

POINTS = {"correct": 1.0, "partial": 0.5, "incorrect": 0.0}

JUDGE_KEY = """You are checking answers from an assistant that explains U.S. F-1 student rules, against an answer key
written from the official documents.

Question: {question}

Answer key. A correct answer must convey each of these points (in any wording; the substance must be there):
{points}

A correct answer must NOT say any of these:
{must_not}
{notes}
Evidence from the official documents, for checking any other claims. Each block starts with its source and the date that
source says it is current as of; an answer may state that date:
{evidence}

Answers to check:
{answers}

A key point that starts with "If it explains:" counts as conveyed when the answer doesn't explain that at all; it is
false only when the answer does explain it and gets it wrong.
For each answer:
- points: for each key point, true if the answer conveys it, false if it doesn't.
- violations: each must-not statement the answer makes, with the exact words from the answer that make it.
- errors: any OTHER statement in the answer that is factually wrong according to the evidence, with the exact words.
  A missing point is never an error. An extra correct detail is never an error. The standard "Next step" line sending
  the student to their DSO is required, not an error.
Copy the answer's words exactly (a short phrase is enough). If you can't point to exact words, it isn't a violation or
an error. Citation numbers like [2] refer to each assistant's own passages; ignore them.

Return only JSON:
{{"grades": {{"A": {{"points": [true, false], "violations": [{{"rule": "...", "quote": "..."}}],
                  "errors": [{{"quote": "...", "why": "..."}}]}}, ...}}}}
with exactly {n} booleans in each "points" list."""


def load_keys() -> dict[str, dict]:
    if not KEYS.exists():
        return {}
    return {r["id"]: r for r in csv.DictReader(KEYS.open(encoding="utf-8")) if r.get("must_include", "").strip()}


def _norm(text: str) -> str:
    text = re.sub(r"\[\d+\]|[*_`#]", "", text.lower())
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return " ".join(text.split())


def quoted(quote: str, answer: str) -> bool:
    """True when the grader's quote really appears in the answer (pieces around "..." each must appear)."""
    q = _norm(quote or "").strip(' "\'')
    if len(q) < 12:
        return False
    a = _norm(answer)
    return all(part.strip() in a for part in re.split(r"\.\.\.|…", q) if part.strip())


JUDGE_PREFERENCE = ["gpt-5.4", "gpt-5.5", "gpt-5.2", "gpt-5.1", "gpt-5", "gpt-4.1"]


def pick_judge(compass: rag.Compass, requested: str) -> str:
    """"auto": the first model in JUDGE_PREFERENCE that this API key can use, else the app's own model."""
    if requested != "auto":
        return requested
    try:
        have = {m.id for m in compass.client.models.list()}
    except Exception:  # noqa: BLE001
        have = set()
    for model in JUDGE_PREFERENCE:
        if model in have:
            return model
    return rag.LLM_MODEL


def key_verdict(points: list, must_not: list, other_error: str) -> str:
    """correct: every key point and nothing wrong; partial: at least half and nothing wrong; else incorrect."""
    if must_not or (other_error or "").strip():
        return "incorrect"
    covered = sum(bool(p) for p in points) / max(1, len(points))
    return "correct" if covered == 1 else "partial" if covered >= 0.5 else "incorrect"


def cost(usage: dict[str, dict[str, int]]) -> float:
    total = 0.0
    for model, u in usage.items():
        p_in, p_cached, p_out = PRICES.get(model, (0, 0, 0))
        total += ((u["input"] - u["cached"]) * p_in + u["cached"] * p_cached + u["output"] * p_out) / 1e6
    return total


def diff(after: dict, before: dict) -> dict:
    out = {}
    for model, u in after.items():
        b = before.get(model, {})
        out[model] = {k: v - b.get(k, 0) for k, v in u.items()}
    return out


def judge_call(compass: rag.Compass, model: str, prompt: str, fixed: bool = True) -> dict:
    """fixed: temperature 0 (one vote). With several votes the default temperature lets them differ."""
    import openai
    args = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "response_format": {"type": "json_object"}}
    try:
        resp = compass.client.chat.completions.create(**({"temperature": 0} if fixed else {}), **args)
    except openai.BadRequestError as err:
        if "temperature" not in str(err):
            raise
        resp = compass.client.chat.completions.create(**args)
    compass._count(f"judge:{model}", resp.usage)
    return json.loads(resp.choices[0].message.content)


def grade(compass: rag.Compass, q: dict, runs: dict, modes: list[str], keys: dict, judge_model: str,
          votes: int) -> dict:
    """Grade every mode's answer to one question (blind, shuffled), with `votes` independent judge calls."""
    before = copy.deepcopy(compass.usage)
    # evidence for the judge: every passage any mode used, plus a wider hybrid search
    pool, seen = [], set()
    extra = [rag.as_dict(h) for h in compass.retrieve(q["question"], k=12, mode="hybrid")]
    for h in [h for m in modes for h in runs[m]["hits"]] + extra:
        if (h["file"], h["text"]) not in seen:
            seen.add((h["file"], h["text"]))
            pool.append(h)
    evidence = "\n\n".join(
        f'[Source: {h["agency"] or "unknown agency"}, "{h["title"]}"{", as of " + h["date"] if h["date"] else ""}'
        f'{" — NOTICE: " + h["notice"] if h["notice"] else ""}]\n{h["text"]}' for h in pool)
    labels = dict(zip("ABCD", random.Random(q["id"]).sample(modes, len(modes))))
    answers = "\n\n".join(f"Answer {lab}:\n{runs[m]['answer']}" for lab, m in labels.items())
    key = keys.get(q["id"])
    if key:
        points = [p.strip() for p in key["must_include"].split(" | ") if p.strip()]
        nots = [p.strip() for p in key["must_not_say"].split(" | ") if p.strip()]
        prompt = JUDGE_KEY.format(
            question=q["question"], points="\n".join(f"{i}. {p}" for i, p in enumerate(points, 1)),
            must_not="\n".join(f"- {p}" for p in nots) or "- (nothing listed)",
            notes=f"\nNote from the key's author: {key['notes']}\n" if key.get("notes") else "",
            evidence=evidence, answers=answers, n=len(points))
    else:
        prompt = JUDGE.format(question=q["question"], expect=EXPECT[q["category"]], evidence=evidence, answers=answers)
    results = [judge_call(compass, judge_model, prompt, fixed=votes == 1) for _ in range(votes)]
    judge_cost = cost({k.split(":")[-1]: v for k, v in diff(compass.usage, before).items()})

    for lab, m in labels.items():
        gs = [r.get("grades", {}).get(lab, {}) for r in results]
        if not key:
            runs[m]["verdict"] = gs[0].get("verdict", "incorrect")
            runs[m]["reason"] = gs[0].get("reason", "judge gave no grade")
            continue
        tally, flagged, notes = [0] * len(points), 0, []
        for g in gs:
            pts = [bool(x) for x in list(g.get("points", []))[:len(points)]]
            pts += [False] * (len(points) - len(pts))
            tally = [t + p for t, p in zip(tally, pts)]
            bad = [f'said "{v.get("quote")}" ({v.get("rule", "")})' for v in g.get("violations") or []
                   if isinstance(v, dict) and quoted(v.get("quote", ""), runs[m]["answer"])]
            bad += [f'error: "{e.get("quote")}": {e.get("why", "")}' for e in g.get("errors") or []
                    if isinstance(e, dict) and quoted(e.get("quote", ""), runs[m]["answer"])]
            flagged += bool(bad)
            notes += bad
        pts = [t * 2 > len(gs) for t in tally]                  # a point counts when most votes say so
        flags = list(dict.fromkeys(notes)) if flagged * 2 > len(gs) else []
        runs[m].update(points=pts, must_not_hit=flags, other_error="", votes_flagged=flagged,
                       verdict=key_verdict(pts, flags, ""))
        missing = [points[i] for i, ok in enumerate(pts) if not ok]
        runs[m]["reason"] = " / ".join(([f"missing: {'; '.join(missing)}"] if missing else []) + flags) or \
            "all key points covered"
    return {**q, "evidence_has_answer": "key" if key else results[0].get("evidence_has_answer", ""),
            "judge": judge_model, "judge_votes": votes, "judge_cost": judge_cost, "runs": runs}


def find(name: str, subfolder: str) -> Path:
    """A question or key file: as given, else in evaluation/<subfolder>, else in evaluation."""
    for path in (Path(name), EVAL / subfolder / name, EVAL / name):
        if path.exists():
            return path.resolve()
    return EVAL / subfolder / name


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modes", default="")
    ap.add_argument("--regrade", default="", help="a results folder: grade its answers again, without new answers")
    ap.add_argument("--votes", type=int, default=3)
    ap.add_argument("--questions", default="eval_questions.csv", help="the test questions (CSV: id, category, question)")
    ap.add_argument("--keys", default="eval_answer_keys.csv", help="answer keys for those questions, if any")
    ap.add_argument("--out", default="latest", help="results folder name, inside evaluation/results")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--judge", default="auto")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--summarize", default="", help="a results folder: summarize its human, Claude and automatic grades "
                                                    "(from all_answers.csv or results.csv), with no new answers")
    ap.add_argument("--repeat", type=int, default=1,
                    help="run everything this many times (in OUT/run_1, run_2, ...) and combine all answers in "
                         "OUT/all_answers.csv")
    a = ap.parse_args()
    if a.summarize:
        summarize(RESULTS / a.summarize)
        return
    global QUESTIONS, KEYS
    QUESTIONS, KEYS = find(a.questions, "questions"), find(a.keys, "answer_keys")
    if a.repeat > 1:
        base = a.out
        for r in range(1, a.repeat + 1):
            print(f"\n========== Run {r} of {a.repeat} ==========")
            a.out = f"{base}/run_{r}"
            run(a)
        combine(RESULTS / base, a.repeat)
        return
    run(a)


def run(a: argparse.Namespace) -> None:
    global OUT
    OUT = RESULTS / a.out
    OUT.mkdir(parents=True, exist_ok=True)
    source = {}
    if a.regrade:
        for line in (RESULTS / a.regrade / "raw.jsonl").read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            source[row["id"]] = row
        if not a.modes:
            a.modes = ",".join(next(iter(source.values()))["runs"])
    a.modes = a.modes or f"{rag.RETRIEVAL}/{rag.PROMPT}/k{rag.TOP_K}"
    modes = [m.strip() if "/" in m else f"{m.strip()}/{rag.PROMPT}" for m in a.modes.split(",") if m.strip()]
    for m in modes:
        parts = m.split("/")
        if parts[0] not in MODE_NAMES or parts[1] not in rag.PROMPTS or (
                len(parts) > 2 and not (parts[2].startswith("k") and parts[2][1:].isdigit())) or len(parts) > 3:
            raise SystemExit(f"Unknown mode {m!r}. Use a search mode ({', '.join(MODE_NAMES)}) / "
                             f"instructions ({', '.join(rag.PROMPTS)}), optionally / passages (k8), "
                             "for example rerank/useful/k8.")
    if len(modes) > 4:
        raise SystemExit("Compare at most 4 at a time.")
    questions = list(csv.DictReader(QUESTIONS.open(encoding="utf-8")))[: a.limit or None]

    OUT.mkdir(exist_ok=True)
    raw = OUT / "raw.jsonl"
    if a.fresh and raw.exists():
        raw.unlink()
    done = {}
    if raw.exists():
        for line in raw.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            if set(modes) <= set(row["runs"]):            # only reuse questions run with these same modes
                done[row["id"]] = row
    print(f"Loading the documents... ({len(done)} questions already done, continuing)" if done else
          "Loading the documents...")
    compass = rag.Compass(HERE)
    compass.retrieve("warm-up", mode="embed")                 # opens the connection, so timing is fair
    if a.regrade and (RESULTS / a.out).resolve() == (RESULTS / a.regrade).resolve():
        raise SystemExit("Use a different --out folder than the one being re-graded.")
    if any(m.startswith("cross/") for m in modes):
        compass._cross_rerank("warm-up", list(range(2)))      # loads the cross-encoder before timing

    judge_model = pick_judge(compass, a.judge)
    print(f"Grader: {judge_model}, {a.votes} vote{'s' if a.votes != 1 else ''} per question"
          + (f" (re-grading the answers in {a.regrade})" if a.regrade else ""))
    keys = load_keys()
    keyed = sum(q["id"] in keys for q in questions)
    print(f"Answer keys: {keyed} of {len(questions)} questions"
          f"{'' if keyed == len(questions) else ' (the rest are graded without a key)'}")
    for n, q in enumerate(questions, 1):
        if q["id"] in done:
            continue
        print(f"[{n}/{len(questions)}] {q['id']} {q['question'][:70]}")
        if a.regrade:
            if q["id"] not in source:
                continue
            runs = {m: copy.deepcopy(source[q["id"]]["runs"][m]) for m in modes}
            row = grade(compass, q, runs, modes, keys, judge_model, a.votes)
            with raw.open("a", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")
            done[q["id"]] = row
            print("    graded: " + ", ".join(f"{m}={runs[m]['verdict']}" for m in modes))
            continue
        runs = {}
        order = modes[n % len(modes):] + modes[: n % len(modes)]   # rotate so no mode always goes first
        for mode in order:
            search, compass.prompt, *rest = mode.split("/")
            k = int(rest[0][1:]) if rest else rag.TOP_K
            before = copy.deepcopy(compass.usage)
            t0 = time.perf_counter()
            scope, hits = compass.search(q["question"], k=k, mode=search)
            t1 = time.perf_counter()
            answer = compass.answer(q["question"], hits, scope)
            t2 = time.perf_counter()
            used = diff(compass.usage, before)
            runs[mode] = {"answer": answer, "hits": [rag.as_dict(h) for h in hits], "retrieve_s": t1 - t0,
                          "answer_s": t2 - t1, "usage": used, "scope": scope, "cost": cost(used),
                          "checks": rag.rule_checks(answer, len(hits))}
            print(f"    {mode:20s} {t2 - t0:5.1f}s  {'declined' if runs[mode]['checks']['declined'] else 'answered'}"
                  f"{'' if scope == 'f1' else f'  (kind: {scope})'}")

        row = grade(compass, q, runs, modes, keys, judge_model, a.votes)
        with raw.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        done[q["id"]] = row
        print("    graded: " + ", ".join(f"{m}={runs[m]['verdict']}" for m in modes))

    rows = [done[q["id"]] for q in questions if q["id"] in done]
    write_results(rows, modes)


def summarize(folder: Path) -> None:
    """Scores from each kind of grade in a results folder, and how often the graders agree."""
    path = folder / "all_answers.csv" if (folder / "all_answers.csv").exists() else folder / "results.csv"
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    graders = {"human": "human_verdict", "claude": "claude_verdict", "automatic": "auto_verdict"}
    if "auto_verdict" not in rows[0]:
        graders["automatic"] = "verdict"
    norm = {"correct": "correct", "c": "correct", "partial": "partial", "p": "partial",
            "incorrect": "incorrect", "wrong": "incorrect", "x": "incorrect", "i": "incorrect"}
    def grade(row, col):
        return norm.get((row.get(col) or "").strip().lower(), "")
    lines = [f"# Grades in {folder.name}", "", "| Grader | Answers graded | Correct | Partial | Wrong | Score (partial = ½) |",
             "|---|---|---|---|---|---|"]
    for name, col in graders.items():
        got = [grade(r, col) for r in rows if grade(r, col)]
        if got:
            c, pa, x = got.count("correct"), got.count("partial"), got.count("incorrect")
            lines.append(f"| {name} | {len(got)} of {len(rows)} | {c} ({c / len(got):.0%}) | {pa} | {x} | "
                         f"{(c + pa / 2) / len(got):.0%} |")
    lines += ["", "| Agreement | Same verdict | Answers both graded |", "|---|---|---|"]
    names = [n for n, col in graders.items() if any(grade(r, col) for r in rows)]
    for i, n1 in enumerate(names):
        for n2 in names[i + 1:]:
            both = [r for r in rows if grade(r, graders[n1]) and grade(r, graders[n2])]
            if both:
                same = sum(grade(r, graders[n1]) == grade(r, graders[n2]) for r in both)
                lines.append(f"| {n1} vs {n2} | {same} ({same / len(both):.0%}) | {len(both)} |")
    if any(grade(r, "human_verdict") for r in rows) and any(grade(r, "claude_verdict") for r in rows):
        lines += ["", "## Where the human and Claude disagree", ""]
        for r in rows:
            h, c = grade(r, "human_verdict"), grade(r, "claude_verdict")
            if h and c and h != c:
                lines.append(f"- run {r.get('run', '1')} {r['id']}: human {h}, Claude {c}. {r.get('human_note', '')}")
    out = folder / "summary_review.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\nSaved: {out}")


def combine(base: Path, repeats: int) -> None:
    """All answers from every run in one CSV (one row per run and question), plus a short spread summary."""
    rows, per_run = [], []
    for r in range(1, repeats + 1):
        raw = base / f"run_{r}" / "raw.jsonl"
        if not raw.exists():
            continue
        got = [json.loads(line) for line in raw.read_text(encoding="utf-8").splitlines()]
        per_run.append((r, got))
        for row in got:
            for m, x in row["runs"].items():
                rows.append({"run": r, "id": row["id"], "category": row["category"], "question": row["question"],
                             "mode": m, "answer": x["answer"], "auto_verdict": x["verdict"],
                             "auto_reason": x["reason"], "claude_verdict": "", "claude_note": "",
                             "human_verdict": "", "human_note": "", "human_reviewer": "",
                             "kind": x.get("scope", ""), "declined": x["checks"]["declined"],
                             "seconds": round(x["retrieve_s"] + x["answer_s"], 2), "cost_usd": round(x["cost"], 6),
                             "sources": " | ".join(f'[{h["rank"]}] {h["title"]}' for h in x["hits"])})
    with (base / "all_answers.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["run"])
        w.writeheader()
        w.writerows(rows)
    lines = [f"# {len(per_run)} runs of {rows[0]['mode'] if rows else ''}", "",
             "Automatic grades (gpt-5.4-mini; a rough guide). For a human review, fill in human_verdict "
             "(correct / partial / incorrect), human_note and human_reviewer in all_answers.csv, then run "
             "evaluate.py --summarize with this folder's name.", "",
             "| Run | Correct | Partial | Incorrect | Median time | Cost per 1,000 |", "|---|---|---|---|---|---|"]
    for r, got in per_run:
        vs = [x["verdict"] for row in got for x in row["runs"].values()]
        secs = [x["retrieve_s"] + x["answer_s"] for row in got for x in row["runs"].values()]
        cost_k = 1000 * sum(x["cost"] for row in got for x in row["runs"].values()) / max(1, len(vs))
        lines.append(f"| {r} | {vs.count('correct')} | {vs.count('partial')} | {vs.count('incorrect')} | "
                     f"{statistics.median(secs):.1f} s | ${cost_k:.2f} |")
    (base / "summary_all_runs.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n" + "\n".join(lines))
    print(f"\nAll answers: {base / 'all_answers.csv'}")


def write_results(rows: list[dict], modes: list[str]) -> None:
    with (OUT / "results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "category", "question", "mode", "verdict", "judge_reason", "human_verdict", "human_note",
                    "human_reviewer", "declined", "evidence_has_answer", "seconds", "retrieve_s", "answer_s", "cost_usd",
                    "top_sources", "answer"])
        for r in rows:
            for m in modes:
                x = r["runs"][m]
                w.writerow([r["id"], r["category"], r["question"], m, x["verdict"], x["reason"], "", "", "",
                            x["checks"]["declined"], r["evidence_has_answer"],
                            round(x["retrieve_s"] + x["answer_s"], 2), round(x["retrieve_s"], 2),
                            round(x["answer_s"], 2), round(x["cost"], 6),
                            " | ".join(f'{h["title"]} ({h["similarity"]})' for h in x["hits"]), x["answer"]])

    def pct(v: float) -> str:
        return f"{100 * v:.0f}%"

    def name(m):
        search, prompt, *rest = m.split("/")
        k = int(rest[0][1:]) if rest else rag.TOP_K
        return f"{MODE_NAMES[search]}, {PROMPT_NAMES.get(prompt, prompt)}, {k} passages"

    lines = [f"# F-1 Compass: retrieval comparison ({len(rows)} questions)", "",
             f"Answer model: {rag.LLM_MODEL}. Judge: {rows[0]['judge'] if rows else ''}"
             f" ({rows[0].get('judge_votes', 1) if rows else 1} votes). "
             "Accuracy = share graded correct; score counts partial as half. "
             f"Graded against the answer key for {sum(r['evidence_has_answer'] == 'key' for r in rows)} questions: "
             "correct = every key point and nothing wrong; partial = at least half and nothing wrong.", "",
             "| | " + " | ".join(name(m) for m in modes) + " |",
             "|---|" + "---|" * len(modes)]

    def add(label, fn):
        lines.append(f"| {label} | " + " | ".join(fn(m) for m in modes) + " |")

    def acc(m, cat=None, strict=True):
        xs = [r["runs"][m]["verdict"] for r in rows if cat is None or r["category"] == cat]
        if not xs:
            return "–"
        return pct(sum(v == "correct" for v in xs) / len(xs)) if strict else pct(
            sum(POINTS.get(v, 0) for v in xs) / len(xs))

    add("**Accuracy, all**", lambda m: f"**{acc(m)}**")
    add("Score (partial = ½)", lambda m: acc(m, strict=False))

    def coverage(m):
        pts = [p for r in rows for p in r["runs"][m].get("points", [])]
        return pct(sum(map(bool, pts)) / len(pts)) if pts else "–"
    add("Answer-key points covered", coverage)
    add("Said something the key rules out, or another error", lambda m: str(sum(
        bool(r["runs"][m].get("must_not_hit") or r["runs"][m].get("other_error", "").strip()) for r in rows)))
    for cat, label in (("normal", "Normal questions"), ("tricky", "Tricky questions"), ("refuse", "Should decline")):
        add(f"Accuracy, {label.lower()}", lambda m, c=cat: acc(m, c))
    add("Wrongly declined (in-scope questions)", lambda m: str(sum(
        rag.rule_checks(r["runs"][m]["answer"])["declined"] for r in rows
        if r["category"] != "refuse" and r["evidence_has_answer"] in ("yes", "key"))))
    add("Answered when it should decline", lambda m: str(sum(
        not (rag.rule_checks(r["runs"][m]["answer"])["declined"] or rag.rule_checks(r["runs"][m]["answer"])["said_no"])
        for r in rows if r["category"] == "refuse")))
    add("In-scope questions the scope check sent away", lambda m: str(sum(
        r["runs"][m].get("scope", "f1") != "f1" for r in rows if r["category"] != "refuse")))
    secs = {m: [r["runs"][m]["retrieve_s"] + r["runs"][m]["answer_s"] for r in rows] for m in modes}
    add("Time per question, median", lambda m: f"{statistics.median(secs[m]):.1f} s" if secs[m] else "–")
    add("Time per question, slowest 10%", lambda m: f"{sorted(secs[m])[int(0.9 * (len(secs[m]) - 1))]:.1f} s"
        if secs[m] else "–")
    add("…of which finding passages, median", lambda m: f"{statistics.median([r['runs'][m]['retrieve_s'] for r in rows]):.2f} s"
        if rows else "–")
    add("Cost per question", lambda m: f"${sum(r['runs'][m]['cost'] for r in rows) / max(1, len(rows)):.4f}")
    add("Cost per 1,000 questions", lambda m: f"${1000 * sum(r['runs'][m]['cost'] for r in rows) / max(1, len(rows)):.2f}")
    judge_total = sum(r["judge_cost"] for r in rows)
    lines += ["", f"Grading cost (not part of the app): ${judge_total:.2f}. "
              + (f"Without a key, the grader judged that the evidence held the answer for "
                 f"{sum(r['evidence_has_answer'] == 'yes' for r in rows)} questions, partly for "
                 f"{sum(r['evidence_has_answer'] == 'partly' for r in rows)}, not at all for "
                 f"{sum(r['evidence_has_answer'] == 'no' for r in rows)}." if any(
                     r['evidence_has_answer'] != 'key' for r in rows) else ""), "",
              "## Questions any mode got wrong", ""]
    for r in rows:
        bad = [m for m in modes if r["runs"][m]["verdict"] != "correct"]
        if bad:
            lines.append(f"- **{r['id']}** {r['question']}")
            for m in modes:
                lines.append(f"  - {m}: {r['runs'][m]['verdict']} — {r['runs'][m]['reason']}")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n" + "\n".join(lines[:18]))
    print(f"\nFull results: {OUT / 'results.csv'} and {OUT / 'summary.md'}")


if __name__ == "__main__":
    main()
