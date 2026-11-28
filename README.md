# Exam AI Grader

A teacher uploads an exam and student responses as PDFs, sets a rubric and answer key, and receives a score and feedback for each question. The application handles text and images. The accompanying study asks how closely three multimodal LLMs match reference grades and whether a second review improves their scores.

[Video walkthrough](https://www.youtube.com/watch?v=LI2flm_fNZA) · [Hosted app](https://exam-ai-grader.vercel.app/) · [Evaluation notebook](experiments/Automatic_Question_Grading.ipynb)

## Does a review pass improve grading?

Across 160 question responses, the effect depended on the subject and model. On computer networking, a review pass reduced error for all three models. On the synthetic programming set, it reduced error only for o4-mini-high.

| Dataset | Responses | o4-mini-high | Gemini 2.5 Pro | Gemini 2.5 Flash |
| --- | ---: | ---: | ---: | ---: |
| Introductory science | 60 | 0.1379 → 0.1526 | 0.1338 → 0.1435 | 0.1569 → 0.1383 |
| Computer networking | 50 | 0.1435 → 0.1260 | 0.1343 → 0.1065 | 0.1544 → 0.1374 |
| Programming (synthetic) | 50 | 0.1535 → 0.1505 | 0.1330 → 0.1395 | 0.1325 → 0.1410 |

Each cell shows mean absolute error **before → after review**, calculated against the normalized reference grade, with one vote per question response. An error of 0.10 corresponds to ten percentage points of the available score. These comparisons describe the three published datasets.

Recompute the table from the [saved grades](experiments/results/) using Python 3. This takes no API keys or third-party packages.

```sh
python3 experiments/summarize_results.py
```

The [notebook](experiments/Automatic_Question_Grading.ipynb) also breaks results down by question and computes RMSE, correlation and quadratic-weighted Cohen’s kappa.

## Inside the application

- The [grading pipeline](src/server/actions/ai-assistant/assessment-grader/assessment-grader-actions.ts) evaluates responses against the rubric and answer key. An optional reviewer checks grading quality.
- Teachers can generate a [rubric](src/server/actions/ai-assistant/assessment-rubric-generator/) and an [answer key](src/server/actions/ai-assistant/answer-key-generator/), inspect scores by question or student, and export results as CSV.
- The Next.js application stores assessment records in the browser using PGlite and Drizzle. Server-side grading calls reach the selected model through the [provider adapter](src/lib/ai-sdk.ts) and Helicone.

## Run locally

Copy the environment template, set `LLM_PROVIDER` and `LLM_MODEL` for a model that supports PDF input, and supply its provider key and your Helicone key. The template also includes settings for the optional reviewer. The teacher interface is in Portuguese.

```sh
cp .env.example .env
# Fill in .env before starting the app.
pnpm install --frozen-lockfile
pnpm dev
```

Open http://localhost:3000.
