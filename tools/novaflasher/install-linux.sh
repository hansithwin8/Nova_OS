#!/usr/bin/env bash
set -euo pipefail

APP_DIR="${HOME}/.local/lib/novaflasher"
BIN_DIR="${HOME}/.local/bin"
SERVICE_DIR="${HOME}/.config/systemd/user"

command -v python3 >/dev/null 2>&1 || {
  echo "Python 3 is required. Install it with your distribution's package manager."
  exit 1
}

mkdir -p "$APP_DIR" "$BIN_DIR" "$SERVICE_DIR"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [ -f "$SCRIPT_DIR/novaflasher.py" ]; then
  install -m 0644 "$SCRIPT_DIR/novaflasher.py" "$APP_DIR/novaflasher.py"
else
  command -v curl >/dev/null 2>&1 || { echo "curl is required to download the helper."; exit 1; }
  curl -fsSL "https://raw.githubusercontent.com/hansithwin8/Nova_OS/main/tools/novaflasher/novaflasher.py" -o "$APP_DIR/novaflasher.py"
fi

cat > "$BIN_DIR/novaflasher" <<EOF
#!/usr/bin/env bash
exec python3 "$APP_DIR/novaflasher.py"
EOF
chmod 0755 "$BIN_DIR/novaflasher"

cat > "$SERVICE_DIR/novaflasher.service" <<EOF
[Unit]
Description=NovaFlasher local companion

[Service]
ExecStart=$(command -v python3) $APP_DIR/novaflasher.py
Restart=on-failure
RestartSec=3

[Install]
WantedBy=default.target
EOF

if command -v systemctl >/dev/null 2>&1; then
  systemctl --user daemon-reload || true
  systemctl --user enable --now novaflasher.service || true
fi

echo
echo "NovaFlasher status helper installed for this user."
echo "It starts automatically at login when systemd user services are available."
echo "No administrator/root access was requested. Disk writing is not enabled."
echo "If the website does not detect it, run: $BIN_DIR/novaflasher"
