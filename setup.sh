#!/usr/bin/env bash
set -euo pipefail

VERSION_FILE=".python-version"
DEFAULT_PYTHON_VERSION="3.11.9"

# --- Step 1: make sure pyenv itself is installed ---
if ! command -v pyenv &> /dev/null; then
    echo "pyenv not found."
    echo "Install it with: brew install pyenv"
    echo "Then add to your shell config (~/.zshrc):"
    echo '  eval "$(pyenv init -)"'
    echo "and restart your terminal before re-running this script."
    exit 1
fi

# --- Step 2: determine which Python version to use ---
# If .python-version already exists (e.g. checked into git), respect it.
# Otherwise, create it with the default so this becomes the pin going forward.
if [ -f "$VERSION_FILE" ]; then
    PYTHON_VERSION="$(cat "$VERSION_FILE")"
    echo "Found $VERSION_FILE — using pinned version: $PYTHON_VERSION"
else
    PYTHON_VERSION="$DEFAULT_PYTHON_VERSION"
    echo "No $VERSION_FILE found — pinning to default: $PYTHON_VERSION"
fi

# --- Step 3: make sure that Python version is installed via pyenv ---
if ! pyenv versions --bare | grep -qx "$PYTHON_VERSION"; then
    echo "Python $PYTHON_VERSION not installed via pyenv. Installing..."
    pyenv install "$PYTHON_VERSION"
fi

# --- Step 4: pin this directory to that version (writes .python-version if missing) ---
pyenv local "$PYTHON_VERSION"

# --- Step 5: resolve the actual interpreter path pyenv will use here ---
PYTHON_BIN="$(pyenv which python)"
echo "Using $($PYTHON_BIN --version) at $PYTHON_BIN"

# --- Step 6: recreate the venv cleanly using that interpreter ---
if [ -d "venv" ]; then
    echo "Removing existing venv/"
    rm -rf venv
fi

"$PYTHON_BIN" -m venv --copies venv
source venv/bin/activate

pip install --upgrade pip
pip install -e ".[dev]"

echo ""
echo "Setup complete. Activate with: source venv/bin/activate"
