#!/usr/bin/env bash
# Deploy web search + financial services tools to Reachy Mini.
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

echo "1/5  Creating tools directory on robot..."
$SSH "mkdir -p $TOOLS_DIR"

echo "2/5  Copying tool files..."
$SCP tools/web_search.py         "$ROBOT_USER@$ROBOT_IP:$TOOLS_DIR/web_search.py"
$SCP tools/financial_services.py "$ROBOT_USER@$ROBOT_IP:$TOOLS_DIR/financial_services.py"

echo "3/5  Installing Python dependencies on robot..."
$SSH "pip install --quiet tavily-python yfinance"

echo "4/5  Patching $APP_ENV on robot..."
$SSH "
    touch $APP_ENV
    # Remove any existing lines so we don't duplicate them.
    sed -i '/TAVILY_API_KEY/d; /REACHY_MINI_EXTERNAL_TOOLS_DIRECTORY/d; /AUTOLOAD_EXTERNAL_TOOLS/d' $APP_ENV
    # Append the new values.
    printf '\n# Web search + financial services (added by deploy.sh)\nTAVILY_API_KEY=%s\nREACHY_MINI_EXTERNAL_TOOLS_DIRECTORY=%s\nAUTOLOAD_EXTERNAL_TOOLS=true\n' \
        '$TAVILY_KEY' '$TOOLS_DIR' >> $APP_ENV
    echo '.env updated.'
"

echo "5/5  Done."
echo ""
echo "Restart the conversation app on the robot to activate both tools."
echo "Web search test:       \"Was sind die aktuellen Nachrichten?\""
echo "Financial data tests:"
echo "  Stock:   \"Was ist der aktuelle Kurs von Apple?\""
echo "  Crypto:  \"Wie hoch ist der Bitcoin Kurs?\""
echo "  Forex:   \"Wie ist der aktuelle EUR/USD Kurs?\""
echo "  Index:   \"Wie steht der DAX gerade?\""
