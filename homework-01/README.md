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

| # | 姿势 | 一个人怎么拍 |
|---|---|---|
| 01 | 背影远眺 | 三脚架放身后，定时拍；不用看镜头，最不尴尬 |
| 02 | 回眸一瞥 | 连拍模式，边走边回头，挑最自然的一张 |
| 03 | 台阶侧坐 | 手机放低一点，略仰拍，显腿长 |
| 04 | 迎面走来 | 连拍 + 定时，来回走几趟 |
| 05 | 倚靠栏杆 | 侧后方 45° 拍，带上远景 |
| 06 | 咖啡窗边 | 手机靠在桌上的杯子或包上，侧脸逆光 |
| 07 | 张开双臂 | 背影 + 广角，人放在画面下三分之一 |
| 08 | 行李箱小坐 | 车站长镜头，留出纵深 |
| 09 | 门框框景 | 人站在框里，手机放远一点用框做构图 |
| 10 | 低头看地图 | 抓拍感，假装没注意镜头 |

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
