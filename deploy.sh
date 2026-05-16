#!/usr/bin/env bash
# Deploy web search tool to Reachy Mini and patch the app's .env file.
# Usage:  bash deploy.sh <TAVILY_API_KEY>
# Example: bash deploy.sh tvly-xxxxxxxxxxxx

set -euo pipefail

ROBOT_IP="192.168.0.162"
ROBOT_USER="pollen"
ROBOT_PASS="root"
TOOLS_DIR="/home/pollen/reachy-mini-with-webaccess/tools"
# Adjust this path if your conversation app lives elsewhere on the robot.
APP_ENV="/home/pollen/reachy_mini_conversation_app/.env"

TAVILY_KEY="${1:-}"
if [[ -z "$TAVILY_KEY" ]]; then
    echo "Usage: bash deploy.sh <TAVILY_API_KEY>"
    exit 1
fi

# sshpass lets us pass the password non-interactively.
if ! command -v sshpass &>/dev/null; then
    echo "Install sshpass first:  sudo apt-get install sshpass"
    exit 1
fi

SSH="sshpass -p $ROBOT_PASS ssh -o StrictHostKeyChecking=no $ROBOT_USER@$ROBOT_IP"
SCP="sshpass -p $ROBOT_PASS scp -o StrictHostKeyChecking=no"

echo "1/4  Creating tools directory on robot..."
$SSH "mkdir -p $TOOLS_DIR"

echo "2/4  Copying web_search.py..."
$SCP tools/web_search.py "$ROBOT_USER@$ROBOT_IP:$TOOLS_DIR/web_search.py"

echo "3/4  Installing tavily-python on robot..."
$SSH "pip install --quiet tavily-python"

echo "4/4  Patching $APP_ENV on robot..."
$SSH "
    touch $APP_ENV
    # Remove any existing tavily/external-tools lines so we don't duplicate them.
    sed -i '/TAVILY_API_KEY/d; /REACHY_MINI_EXTERNAL_TOOLS_DIRECTORY/d; /AUTOLOAD_EXTERNAL_TOOLS/d' $APP_ENV
    # Append the new values.
    printf '\n# Web search (added by deploy.sh)\nTAVILY_API_KEY=%s\nREACHY_MINI_EXTERNAL_TOOLS_DIRECTORY=%s\nAUTOLOAD_EXTERNAL_TOOLS=true\n' \
        '$TAVILY_KEY' '$TOOLS_DIR' >> $APP_ENV
    echo '.env updated.'
"

echo ""
echo "Done. Restart the conversation app on the robot to activate web search."
echo "Test with: \"Wie hoch ist der Bitcoin Kurs?\""
