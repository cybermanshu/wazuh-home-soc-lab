#!/bin/bash
# Run on: ubuntu-ep (192.168.56.20)
# Purpose: Install OpenSSH server and enroll Wazuh Agent with Manager (192.168.56.10)

set -e

MANAGER_IP="${1:-192.168.56.10}"

echo "[*] Installing and enabling OpenSSH Server..."
sudo apt update && sudo apt install -y openssh-server
sudo systemctl enable --now ssh

echo "[*] Downloading Wazuh Agent 4.9.0..."
wget -q https://packages.wazuh.com/4.9/apt/pool/main/w/wazuh-agent/wazuh-agent_4.9.0-1_amd64.deb

echo "[*] Installing Wazuh Agent and pointing to Manager: ${MANAGER_IP}"
sudo WAZUH_MANAGER="${MANAGER_IP}" dpkg -i ./wazuh-agent_4.9.0-1_amd64.deb

echo "[*] Enabling and starting wazuh-agent service..."
sudo systemctl daemon-reload
sudo systemctl enable wazuh-agent
sudo systemctl start wazuh-agent

echo "[+] Wazuh Agent status:"
sudo systemctl status wazuh-agent --no-pager
