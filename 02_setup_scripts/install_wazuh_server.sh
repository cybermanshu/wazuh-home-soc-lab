#!/bin/bash
# Run on: wazuh-siem (192.168.56.10)
# Purpose: Install Wazuh Manager, Indexer, and Dashboard (All-in-One)

set -e

echo "[*] Updating system packages..."
sudo apt update && sudo apt upgrade -y

echo "[*] Downloading Wazuh 4.9 installation assistant..."
curl -sO https://packages.wazuh.com/4.9/wazuh-install.sh

echo "[*] Running automated all-in-one installation..."
sudo bash ./wazuh-install.sh -a

echo "[+] Done! Save the admin credentials printed above."
echo "[+] Access Dashboard at: https://192.168.56.10"
