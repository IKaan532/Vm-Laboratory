#!/usr/bin/env bash
set -euo pipefail

API_URL="${1:-http://192.168.56.1:8080}"
API_TOKEN="${2:-change-me}"
TAGS_CSV="${3:-prod}"

apt-get update -y
apt-get install -y python3 python3-pip jq curl

mkdir -p /opt/vm-agent
cp -r /vagrant/agent/* /opt/vm-agent/
cd /opt/vm-agent
pip3 install -r requirements.txt

VM_ID="$(hostname)"
cat >/opt/vm-agent/config.yaml <<EOF
api_url: "${API_URL}"
api_token: "${API_TOKEN}"
interval_seconds: 60
vm_id: "${VM_ID}"
tags: [$(echo "$TAGS_CSV" | sed 's/,/", "/g; s/^/"/; s/$/"/')]
provider: "vagrant"
EOF

cat >/etc/systemd/system/vm-agent.service <<'UNIT'
[Unit]
Description=VM Observability Agent
After=network-online.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/vm-agent
ExecStart=/usr/bin/python3 /opt/vm-agent/vm_agent.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
UNIT

systemctl daemon-reload
systemctl enable --now vm-agent

