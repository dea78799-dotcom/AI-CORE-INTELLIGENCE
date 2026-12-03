# Run AI-CORE INTELLIGENCE on Android

This guide runs the API locally on your own Android device. It does not publish the API
to the internet and does not require an AI-provider API key.

## Option A: Termux (recommended)

Install Termux from its official F-Droid or GitHub distribution. Avoid unofficial APK sites.

Open Termux and run:

```bash
pkg update && pkg upgrade
pkg install python git
git clone https://github.com/dea78799-dotcom/AI-CORE-INTELLIGENCE.git
cd AI-CORE-INTELLIGENCE
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e ".[dev]"
```

Start the local API:

```bash
uvicorn ai_core.api.main:app --app-dir src --host 127.0.0.1 --port 8000
```

Keep Termux open while testing. On the same phone, open this address in the browser:

`http://127.0.0.1:8000/docs`

The API is bound to `127.0.0.1`, so it is only reachable from the device itself.

## Test the endpoints

In a second Termux session, activate the environment and run:

```bash
cd AI-CORE-INTELLIGENCE
source .venv/bin/activate
python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8000/health').read().decode())"
```

Expected health response:

```json
{"status":"ok","version":"0.1.0"}
```

To stop the server, return to the server session and press `CTRL+C`.

## Option B: Pydroid 3

Pydroid package compatibility can vary by Android version and device.

1. Download the repository ZIP from GitHub and extract it.
2. In Pydroid's terminal, install dependencies:

```bash
pip install fastapi uvicorn
```

3. Change to the extracted repository folder.
4. Start the API:

```bash
uvicorn ai_core.api.main:app --app-dir src --host 127.0.0.1 --port 8000
```

If the `uvicorn` command is unavailable, try:

```bash
python -m uvicorn ai_core.api.main:app --app-dir src --host 127.0.0.1 --port 8000
```

## Troubleshooting

- `ModuleNotFoundError: No module named 'fastapi'`: install the runtime requirements again.
- `No module named 'ai_core'`: run the command from the repository root and keep `--app-dir src`.
- `Address already in use`: stop the earlier server or use port `8001`.
- Installation errors on Pydroid: use Termux, where standard Python packages are generally easier to manage.

## Safety and limitations

- Keep the host set to `127.0.0.1`. Do not expose this development API publicly.
- Do not paste API keys, passwords, or personal information into the repository.
- This prototype does not connect to ChatGPT, Gemini, or Claude yet.
- The knowledge store is in-memory; stored items disappear when the process stops.
