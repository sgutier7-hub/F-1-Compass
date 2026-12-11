#!/bin/bash
# F-1 Compass for Mac: double-click this file.
# The first time, it installs uv (a small, standard Python installer) and the app's few packages,
# about 1-2 minutes. Everything goes in uv's own cache, not in this folder, and nothing else changes.

cd "$(dirname "$0")" || exit 1
export PATH="$HOME/.local/bin:$PATH"

if ! command -v uv >/dev/null 2>&1; then
    echo "First run: installing uv..."
    if ! curl -LsSf https://astral.sh/uv/install.sh | sh; then
        echo "Couldn't install uv. Check the internet connection and try again."
        read -r -p "Press Enter to close."
        exit 1
    fi
    export PATH="$HOME/.local/bin:$PATH"
fi

echo "Starting F-1 Compass (the first time takes a minute or two)..."
# Python 3.12 downloaded by uv itself, so Anaconda, Homebrew or an old Python on this Mac don't matter.
export UV_PYTHON_PREFERENCE=only-managed
RUN="uv run --no-project --python 3.12 --with-requirements requirements.txt"

# If an earlier install was interrupted, some package files can be missing: check, and reinstall if so.
if ! $RUN python -c "import streamlit, openai, pypdf, numpy, dotenv" >/dev/null 2>&1; then
    echo "Repairing the installed packages (one minute)..."
    uv cache clean >/dev/null 2>&1
fi
$RUN python launch.py
status=$?
if [ $status -ne 0 ]; then
    echo
    echo "Something went wrong. Take a screenshot of this window and send it to your team."
    read -r -p "Press Enter to close."
fi
