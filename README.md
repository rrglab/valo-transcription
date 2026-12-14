# VALO Transcription

Download a podcast episode from its public Apple Podcasts catalog entry, preserve its original audio and source hash, and optionally produce local timestamped transcripts using faster-whisper.

## Quick start

```sh
git clone https://github.com/rrglab/valo-transcription.git
cd valo-transcription
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python transcribe.py --help
```

For transcription, install the optional dependency: `python -m pip install faster-whisper`. Then run `python transcribe.py YOUR_APPLE_PODCAST_EPISODE_URL --language no` (replace the placeholder with an episode URL). Use `--download-only` to omit transcription. Catalog and audio retrieval require network access; the initial Whisper model download may also use the network. Inference runs locally on CPU. Use only media you have permission to download and process. Offline tests mock the catalog; they do not establish audio retrieval or transcription quality.

AI agents: start with [AGENTS.md](AGENTS.md). [RSAL 1.0](LICENSE), source-available.

## Licensing (prospective)
[RSAL 1.0](LICENSE): up to two commercial human users free; from the third a commercial license is required. AI agents do not count. Prior MIT grants remain valid. [Paid subscriptions](https://github.com/rrglab/rrglab/blob/main/COMMERCIAL-SUBSCRIPTION-POLICY.txt).
