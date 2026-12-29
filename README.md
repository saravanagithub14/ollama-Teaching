# Run AI on Your Own Computer with Ollama

Learn to run a language model on your own laptop and talk to it from Python. Your questions stay on your computer, and you don't need an API key.

## What's in this repo

| File | What it is |
|---|---|
| [ollama_chatbot.py](ollama_chatbot.py) | A small chatbot that remembers the conversation |
| [ollama_streaming.py](ollama_streaming.py) | Shows an answer piece by piece as it is written |
| [Ollama_Local_LLMs_Code_Walkthrough.ipynb](Ollama_Local_LLMs_Code_Walkthrough.ipynb) | The full lesson, from first call to your own assistant |
| [requirements.txt](requirements.txt) | The Python packages you need |

## Before you start

Install these first:

- [Ollama](https://ollama.com/download)
- [Python](https://www.python.org/downloads/) 3.9 or newer
- [Git](https://git-scm.com/downloads)
- [VS Code](https://code.visualstudio.com/) with the **Python** and **Jupyter** extensions

You also need about 3 GB of free disk space for the models, plus some for the Python packages.

If VS Code was open while you installed Ollama, close it and open it again.

## Setup

Run these commands in a terminal, one step at a time.

### 1. Check that Ollama works

```
ollama --version
```

You should see a version number. If not, see [Common problems](#common-problems).

### 2. Download the model

This is about 2 GB, so it can take a while.

```
ollama pull llama3.2
```

### 3. Get the code

```
git clone https://github.com/saravanagithub14/ollama-Teaching.git
cd ollama-Teaching
```

### 4. Create a virtual environment

This keeps the packages for this project separate from everything else.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Mac or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Your terminal line should now start with `(.venv)`. Activate it again each time you open a new terminal.

### 5. Install the packages

```
pip install -r requirements.txt
```

## Run the examples

**Chatbot.** Type `exit` to stop.

```
python ollama_chatbot.py
```

Tell it your name, then ask "What is my name?" to see it remember.

**Streaming.** Ask one question and watch the answer appear.

```
python ollama_streaming.py
```

**Notebook**

1. Open the `ollama-Teaching` folder in VS Code.
2. Open `Ollama_Local_LLMs_Code_Walkthrough.ipynb`.
3. Click **Select Kernel**, then **Python Environments**, then `.venv`.
4. Run the cells from top to bottom.

The embeddings section downloads one more small model (about 270 MB).

## Common problems

| Problem | What to do |
|---|---|
| `ollama` is not recognized | Close every VS Code window and open it again. If you open VS Code from another app, such as GitHub Desktop, close that app too. If it still fails, sign out of your computer and back in. |
| `ConnectionError`, `ConnectError` or "connection refused" | Ollama is not running. Start the Ollama app and try again. |
| `model 'llama3.2' not found` | Run `ollama pull llama3.2`. |
| `No module named 'ollama'` | Activate the virtual environment (step 4), then run step 5 again. In the notebook, check that the kernel is `.venv`. |
| PowerShell says running scripts is disabled | Run `Set-ExecutionPolicy -Scope Process Bypass`, then activate again. This only affects the terminal you have open. |
| Answers are very slow, or you run out of memory | Use a smaller model. Run `ollama pull llama3.2:1b`, then change `llama3.2` to `llama3.2:1b` in the code. |

Section 11 of the notebook has a troubleshooting helper that checks for the most common problems.
