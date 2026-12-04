# Agent entry point — valo-transcription

`transcribe.py` is the CLI; `test_transcribe.py` uses mocked catalog data. Read [README.md](README.md) for project scope.

## Verify locally

Use Python from a clean checkout. Run only the fixture commands below; report the exact revision, results and any skips.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python transcribe.py --help
```

## Boundaries

Use only the offline tests and CLI help for baseline verification. Real media fetching and initial model acquisition can use the network; use authorized media only. Mocked tests do not verify a successful download or transcription quality.
