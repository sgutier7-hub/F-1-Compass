# Earlier evaluation runs (December 9-10, 2026)

Kept for history. Scores here are NOT comparable with each other or with the current results: the app,
the grader and (from run 6) the answer key changed between runs. The current baselines are the two
"5 runs" folders one level up.

| Folder | What it tested | Graded by |
|---|---|---|
| run1 | Embeddings only vs hybrid (BM25) vs hybrid + LLM reranker | gpt-5.4-mini, no key; date bug in the grader |
| run2 | Original vs "new" instructions (how-to questions in scope, partial answers) | gpt-5.4-mini, no key |
| run3 | "Helpful no" instructions; 5 vs 8 passages | gpt-5.4-mini, no key |
| run4 | Scope check ("gate") added | gpt-5.4-mini, no key |
| run5 | "Careful" instructions (apply the rules) | gpt-5.4-mini, no key |
| run6 | First run graded against the answer key | gpt-5.4-mini + key; also by hand (manual_review.csv) |
| run6 regraded | Same answers, grader with quotes and 3 votes | gpt-5.4-mini + key |
| run7 | Status notes + school-guidance rule ("complete" instructions) | by hand (manual_review.csv) |
| run8 | Glossary + 30 reranker candidates (the current app) | by hand (manual_review.csv) |
