"""Generate the 10 pose images through a Sana Endpoint and record the times.

One run = one startup, one model load, ten generations (Homework 1).

Usage (standard library only, no install needed):

    1. Create the Sana Endpoint in the Nebius console and note the time you
       clicked Create. Optionally note when its status turned RUNNING.
    2. Right away, run:

           export SANA_URL="https://..."      # the Endpoint's HTTPS URL
           export SANA_TOKEN="..."            # the Endpoint token (never commit it)
           python3 generate.py --gpu L40S --created-at 10:02:30 --running-at 10:04:05

       --created-at / --running-at are local wall-clock times (HH:MM:SS) read
       from the console. Without --created-at, the script start counts as Create.
    3. When it finishes, STOP the Endpoint in the console.

Times are measured on your laptop, so each latency includes the network.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import statistics
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

from prompts import PROMPTS

MODEL = "Efficient-Large-Model/Sana_1600M_1024px_diffusers"
SETTINGS = {
    "size": "512x768",  # portrait; each side a multiple of 32
    "num_inference_steps": 20,
    "guidance_scale": 4.5,
    "negative_prompt": "",
    "seed": 7,  # same seed for every pose, so only the prompt changes
}
HERE = Path(__file__).resolve().parent


def call(base: str, token: str, route: str, body: dict | None = None, timeout: int = 30):
    headers = {"Authorization": f"Bearer {token}"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(
        base.rstrip("/") + route,
        headers=headers,
        data=None if body is None else json.dumps(body).encode(),
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def wait_ready(base: str, token: str, deadline_s: int = 900) -> None:
    """Poll /v1/models until the model answers. RUNNING alone isn't ready (502 while loading)."""
    end = time.monotonic() + deadline_s
    while time.monotonic() < end:
        try:
            data = call(base, token, "/v1/models")
            if data.get("data"):
                return
        except urllib.error.HTTPError as exc:
            # 404: the tunnel URL answers before the container is routed
            if exc.code not in (404, 429, 502, 503, 504):
                raise
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            pass
        time.sleep(2)
    raise TimeoutError("Endpoint not ready in time: check its logs, and STOP it")


def wall_clock(hhmmss: str | None, fallback: float) -> float:
    if not hhmmss:
        return fallback
    t = datetime.strptime(hhmmss, "%H:%M:%S").time()
    return datetime.combine(datetime.now().date(), t).timestamp()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gpu", required=True, help="GPU picked in the Endpoint form, e.g. L40S")
    ap.add_argument("--created-at", help="HH:MM:SS when you clicked Create")
    ap.add_argument("--running-at", help="HH:MM:SS when the console showed RUNNING")
    args = ap.parse_args()

    base, token = os.environ.get("SANA_URL"), os.environ.get("SANA_TOKEN")
    if not base or not token:
        sys.exit("Set SANA_URL and SANA_TOKEN first")

    start = time.time()
    created = wall_clock(args.created_at, start)
    print("Waiting for the model to load ...")
    wait_ready(base, token)
    ready = time.time()

    if args.running_at:
        running = wall_clock(args.running_at, ready)
        startup_s, load_s = running - created, ready - running
    else:  # can't split without the RUNNING time: count it all as load
        startup_s, load_s = 0.0, ready - created
    print(f"Ready. startup {startup_s:.1f} s, model load {load_s:.1f} s")

    out_dir = HERE / "outputs" / datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True)
    assets = []
    for pid, label, prompt in PROMPTS:
        body = {"model": MODEL, "prompt": prompt, "n": 1, "response_format": "b64_json", **SETTINGS}
        t0 = time.perf_counter()
        payload = call(base, token, "/v1/images/generations", body, timeout=300)
        latency = time.perf_counter() - t0
        path = out_dir / f"{pid}.png"
        path.write_bytes(base64.b64decode(payload["data"][0]["b64_json"]))
        assets.append({"id": pid, "label": label, "file": path.name, "latency_s": round(latency, 3)})
        print(f"{pid} {label}: {latency:.2f} s")

    latencies = [a["latency_s"] for a in assets]
    metrics = {
        "mode": "endpoint",
        "gpu": args.gpu,
        "model": MODEL,
        "settings": SETTINGS,
        "startup_s": round(startup_s, 1),
        "load_s": round(load_s, 1),
        "latency_s": latencies,
        "median_s": round(statistics.median(latencies), 3),
        "first_s": latencies[0],
        "assets": assets,
        "prompts": {pid: prompt for pid, _, prompt in PROMPTS},
    }
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n")
    print(f"\nSaved to {out_dir}")
    print(f"Median per image: {metrics['median_s']} s")
    print("\n>>> Now STOP the Endpoint in the Nebius console. <<<")


if __name__ == "__main__":
    main()
