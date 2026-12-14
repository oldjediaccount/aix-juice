# aix-juice

Model-agnostic intelligence amplification and token-optimization research (XCOM / AGENT-AIX).

Research question: does a fixed cognitive-augmentation layer measurably increase the
reasoning, mathematical, scientific and problem-solving capability of an existing AI model?

**Doctrine: PROVEN - NOT CLAIMED.** Results only are published here. Internal machinery,
credentials and private datasets are never published. Every number that appears in this
organisation traces to a signed, hash-anchored receipt; unmeasured configurations stay
unmeasured.

## Campaign (in progress)
Three model families measured twice each (standard vs augmented) on frozen international
benchmark populations, under matched resource budgets and independent solver/evaluator
isolation. Primary metrics: absolute delta, remaining-gap closure, resource-normalised
efficiency. Hypotheses H1-H5 are preregistered and falsifiable; refutations publish with
equal weight.

## Components published in this repo
- `xamp-responses-client.py` — minimal OpenAI Responses-API wire client (stdlib only).
  Pattern extracted from an OpenAI-compatible gateway that serves model families which
  accept the Responses wire only (see codex-style `wire_api = "responses"` providers).
  Works against any base URL: `XAMP_LANE=<base> python3 xamp-responses-client.py <model> "<prompt>"`.

## Results snapshot (2026-12-14) — see RESULTS.md for the full tables
- ARC-AGI-2 protocol family (official evaluation split, 20-task bank): 0/20 exact across
  six protocol variants; best candidate similarity 98.9 percent.
- Three-lane confidence study complete; per-lane root-Brier published in RESULTS.md.

## Integrity
Packs are SHA-256 manifest-signed; signing-key fingerprint (published out-of-band at
xcom.dev/signing-keys): `CB5654C4F51314F5A14B7F95E20728559F5F23C6`
