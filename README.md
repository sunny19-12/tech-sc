# PC AI Assistant (Sofia-style starter)

This project gives you a local **AI assistant for your PC** that can:
- Answer your questions with OpenAI.
- Run safe desktop actions (open apps/websites, type text, set volume).
- Work from a simple terminal interface.

## 1) Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export OPENAI_API_KEY="your_api_key_here"   # Windows PowerShell: $env:OPENAI_API_KEY="..."
```

## 2) Run

```bash
python pc_ai_assistant.py
```

## 3) Example usage

- Ask questions normally:
  - `How can I improve my interview skills?`
- Control your PC with slash commands:
  - `/open_website youtube.com`
  - `/open_app calculator`
  - `/set_volume 35`
  - `/type_text hello from my assistant`

## Available commands

- `/open_app <name>`: open an application
- `/open_website <url>`: open browser URL
- `/type_text <text>`: type text in current active window (needs `pyautogui`)
- `/set_volume <0-100>`: set volume (Linux/macOS in this starter)
- `/shell <cmd>`: use a local utility (try `/shell help`)
- `/help`
- `/quit`

## Local utilities

These commands work without an API key. Python handles them locally without
starting a shell or running external programs.

| Command | Result |
| --- | --- |
| `/shell date` | Local date and time with UTC offset |
| `/shell pwd` | Current working directory |
| `/shell whoami` | Local username |
| `/shell ls` | Sorted names in the current directory, excluding dotfiles |
| `/shell echo hello world` | Prints the supplied text literally |

Only `echo` accepts arguments. For example, `/shell ls -l` is rejected and
`/shell echo $HOME` prints `$HOME`. Quotes, pipes and redirects in echo text
are literal. This restriction applies to `/shell` only. Other desktop actions
such as `/open_app` still launch programs.

Run the local tests with `python -m unittest discover -v`.
