#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-XCOM-Proprietary
# xamp-responses-client.py — OpenAI Responses-wire client (XAMP Art-02 GPT lane)
# Extracted pattern: codex config.toml [model_providers.xcom-bridge]
#   base_url http://omen.bicolor-tint.ts.net:11435/v1 · wire_api "responses"
# Usage: XAMP-LANE=<base> python3 xamp-responses-client.py <model-tag> <prompt-file> [prompt-string]
import json, urllib.request, sys, time, os

def responses_call(base, model, prompt, timeout=180):
    """POST /v1/responses — returns (output_text, usage, raw)."""
    url = base.rstrip("/") + "/responses"
    body = json.dumps({"model": model, "input": prompt}).encode()
    req = urllib.request.Request(url, data=body,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.loads(r.read())
    # Responses-API output shape: {output: [{type: message, content: [{type: output_text, text}]}]}
    texts = []
    for item in d.get("output", []):
        for c in item.get("content", []):
            if c.get("type") in ("output_text", "text"):
                texts.append(c.get("text", ""))
    text = "".join(texts) or d.get("output_text", "")
    return text, d.get("usage", {}), d

def main():
    base = os.environ.get("XAMP_LANE", "http://omen.bicolor-tint.ts.net:11435/v1")
    model = sys.argv[1]
    prompt = open(sys.argv[2]).read() if len(sys.argv) > 2 and os.path.isfile(sys.argv[2]) else (sys.argv[2] if len(sys.argv) > 2 else "Say OK")
    t0 = time.time()
    try:
        text, usage, raw = responses_call(base, model, prompt)
        out = {"model": model, "lane": base, "ok": True, "output_text": text[:2000],
               "usage": usage, "wall_s": round(time.time() - t0, 1),
               "id": raw.get("id"), "status": raw.get("status")}
    except Exception as e:
        out = {"model": model, "lane": base, "ok": False, "error": f"{type(e).__name__}: {e}",
               "wall_s": round(time.time() - t0, 1)}
    print(json.dumps(out, indent=1))
    json.dump(out, open("/tmp/xamp-responses-last.json", "w"), indent=1)
    return 0 if out.get("ok") else 1

if __name__ == "__main__":
    sys.exit(main())
