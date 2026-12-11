# Homework 2: Media Agent

An agent that starts its own GPU (a Serverless Endpoint, then a Job) to make
keyframes, and a separate judge that checks each image against a brief before
any video is made.

Code from lessons 2.1–2.4 of the course, with the Homework 2 changes:

- [03-gpu-tools.ipynb](03-gpu-tools.ipynb) (Q1–Q3): Leo's idea instead of Emma's; the Job agent asks for 6 prompts; the Job tool prints `seconds` and the cost per image.
- [04-judge-loop.ipynb](04-judge-loop.ipynb) (Q4–Q6): a "Homework 2" section at the end with one cell per question.

## What each question needs

| Q | Notebook | GPU credits | Token Factory key | Nebius CLI + bucket |
|---|---|---|---|---|
| 1. Tool calls with an Endpoint | 03 | yes (spot H100) | yes | yes |
| 2. Images from a Job | 03 | yes (spot H100) | yes | yes |
| 3. Cost per image | 03 (from Q2) | — | — | — |
| 4. Judge, shorter brief | 04 | **no** | yes | no |
| 5. Judge consistency | 04 | **no** | yes | no |
| 6. Reviews with one batch | 04 | **no** | yes | no |

Notebook 04 replays recorded images from `judge-fixtures/`, so Q4–Q6 start no GPU.

## Setup

```bash
cd homework-02
uv sync                      # installs the locked dependencies into .venv
cp .env.example .env         # then fill in; .env is git-ignored
```

`.env`:

- `NEBIUS_API_KEY`: a [Token Factory](https://docs.tokenfactory.nebius.com/quickstart) API key (needed for every question)
  - No Token Factory key? Leave it empty and set `OPENROUTER_API_KEY` instead: [`agent_utils.py`](agent_utils.py) then runs the same model, GLM-5.3-Flash, on [OpenRouter](https://openrouter.ai/z-ai/glm-5.3-flash) (paid, a few cents for the homework; the free variant is gone).
- `BUCKET`: an Object Storage bucket name, no `s3://` (Q1–Q2)
- `IMAGE_ENDPOINT`, `VIDEO_ENDPOINT`, `VIDEO_TOKEN`: only for lessons 2.1–2.2, not needed for the homework

For Q1–Q2 also:

- the [Nebius CLI](https://docs.nebius.com/cli/install), logged in with your profile
- the AWS CLI configured for the bucket ([lesson 1.4](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/01-consistent-media-generation-on-serverless-gpus/04-serving-vs-batch.md#set-up-the-cli-and-the-bucket))

## Run

```bash
uv run jupyter lab
```

1. **04-judge-loop.ipynb** (can be done now): run sections 0–4, then the Homework 2 cells.
2. **03-gpu-tools.ipynb** (after the credits arrive): section 0, section 1 (Q1, count the `TOOL CALL` lines), section 2 (Q2 `len(options)`; Q3 is printed by the Job tool), then **Clean up**.

Expected GPU cost, from the lesson's run on spot H100 at $2.07/h: about $0.15 for the Endpoint and $0.12 per Job.

## Clean up

```bash
nebius ai endpoint list      # nothing RUNNING
nebius ai job list           # no unfinished Job
```

## Answers

All questions ran on 2026-12-11, spot H100 in eu-north1, with GLM-5.3-Flash on OpenRouter as the agent and judge model (no Token Factory key).

| Q | Answer |
|---|---|
| 1. Tool calls (Endpoint) | 3 (`start_endpoint`, `generate_image`, `stop_endpoint`) |
| 2. Images from the Jobs | 4 (the 6-prompt call was refused with `ModelRetry`, the retry sent 4) |
| 3. Cost per image | $0.031 (Job ran 215 s for 4 images at $2.07/h) → $0.03 |
| 4. PASS with the shorter brief | 2 (`02-first-image.png`, `h100_k01_illustration.png`) |
| 5. Matches out of 15 | 14 (closest option: 15) |
| 6. Reviews with one batch | 2, no video made |
