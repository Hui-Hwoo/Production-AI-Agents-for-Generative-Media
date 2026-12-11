# Homework 1: GPU Media Worker — Solo Trip Pose Guide

**Idea:** 10 photo poses for solo travelers. When you travel alone there is nobody to
direct you, so these images are a pose reference you can copy with a tripod or a
phone on a ledge and the self-timer.

- Model: Sana 1600M (`Efficient-Large-Model/Sana_1600M_1024px_diffusers`)
- Modality: Image
- Run: Nebius Serverless Endpoint (Sana template), preemptible
- Settings: 512×768, 20 steps, guidance 4.5, seed 7 for every image

![The 10 poses](pose-guide.jpg)

## The 10 poses

Same traveler, same outfit, same seed: only the pose and the place change
(prompts in [prompts.py](prompts.py)).

| # | Pose | How to shoot it alone |
|---|---|---|
| 01 | Back view, looking out | Tripod behind you, self-timer. No need to look at the camera, the least awkward pose |
| 02 | Glance back | Burst mode, look back over your shoulder while walking, keep the most natural frame |
| 03 | Sitting sideways on steps | Phone low, shooting slightly upward, makes legs look longer |
| 04 | Walking toward the camera | Burst mode with the self-timer, walk the same stretch a few times |
| 05 | Leaning on a railing | Shoot from 45° behind, keep the view in the frame |
| 06 | Cafe window | Prop the phone on a cup or bag on the table, side profile against the window light |
| 07 | Arms wide open | Back view with a wide angle, put yourself in the lower third of the frame |
| 08 | Sitting on a suitcase | Along a long train platform, leave depth behind you |
| 09 | Framed in a doorway | Stand inside the frame, phone further back, let the arch frame the shot |
| 10 | Reading a map | Candid feel, act as if you haven't noticed the camera |

## Run it

```bash
cd homework-01
python3 prompts.py                     # check the prompts

# Create the Sana Endpoint in the console, note the Create time, then:
export SANA_URL="https://..."
export SANA_TOKEN="..."                # never commit the token
python3 generate.py --gpu L40S --created-at HH:MM:SS --running-at HH:MM:SS
# -> STOP the Endpoint

python3 cost.py outputs/<run>/metrics.json --price <USD per hour>
```

## Results

Run on 2026-12-11, Sana Endpoint on one preemptible L40S (`gpu-l40s-a`, `1gpu-8vcpu-32gb`), eu-north1.
Images and times: [outputs/20261211-002955/](outputs/20261211-002955/).

| Part | Time | Source |
|---|---|---|
| Startup (create → container started) | 127.4 s | Endpoint logs |
| Model load (container started → `/v1/models` ready) | 56.9 s | `generate.py` |
| Generation, median of 10 (first image 7.3 s, warm-up) | 3.466 s | `generate.py`, network included |

Cost at $0.75 per hour (L40S preemptible): F = $0.0384 per run, c = $0.00072 per image.

| N | Cost per image |
|---|---|
| 1 | $0.0391 |
| 10 | $0.0046 |
| 100 | $0.0011 |
| 1000 | $0.00076 |

## Answers

| Q | Answer |
|---|---|
| 1. Idea | A pose guide for solo travelers: 10 photo poses to copy when taking photos alone with a tripod and self-timer. When I travel alone nobody directs me, so a visual reference makes natural-looking shots much easier. |
| 2. Model | Sana 1600M (Efficient-Large-Model/Sana_1600M_1024px_diffusers) |
| 3. Modality | Image |
| 4. How | Endpoint |
| 5. GPU | L40S |
| 6. Median s per image | 3.466 |
| 7. Cost per image at N = 1000 | $0.00076 |
