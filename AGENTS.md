# AGENTS.md — engine-higgsfield

Rules for anyone changing this engine.

engine-higgsfield is the Higgsfield engine that helmer-transceiver's Generators
call. The contract it keeps is `docs/architecture/ENGINE_CONTRACT.md` on the
Transceiver's master. `README.md` describes the interface and a run.

## How it talks to Higgsfield

- **The key is two-part**: `HIGGSFIELD_API_KEY` is `api_key_id:api_key_secret`,
  sent as `Authorization: Key <that value>`. It is never logged, never written
  to a file, never put in an error message.
- **Each model goes to its own `api_path`**, taken from its catalogue entry.
  Higgsfield has no single generation endpoint.
- **The job is polled at the `status_url` the answer gives**, never one the
  engine builds.
- **Terminal states** are `completed`, `failed`, `nsfw`, `canceled`. `nsfw` is a
  moderation rejection, reported as such, not as a transport failure.
- Wire knowledge (URLs, envelopes, terminal states) lives in
  `engine_higgsfield/transport.py` and `engine_higgsfield/tasks.py`;
  `engine_higgsfield/engine.py` is the loop.

## The catalogue

The catalogue is data: TOML files in `engine_higgsfield/endpoints`, read by
`engine_higgsfield/catalog.py`. Adding a model is a file there, never a branch
in `engine.py`. Rebuild it from Higgsfield's pages with
`python scripts/build_catalogue.py --out engine_higgsfield/endpoints`.

## Rules

1. **Never invent a model, a parameter or a price.** Every entry comes from
   Higgsfield's own pages; the build script reports what it refused to guess,
   and `[pricing]` stays "unset" until a human fills it from the provider.
2. **Fail loud.** An empty result, a success with no file, an undeclared
   parameter sent, a job that never finishes — each is an error with a message,
   never an empty success.
3. **`run()` never raises for a per-file failure**; `EngineError` is for
   pre-flight only.
4. **The scope holds.** Only the generation categories a Generator consumes
   (`SCOPE.md`).

## Tests

```
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q
```

This runs the engine's own tests and the shared conformance suite together; both
must pass.
