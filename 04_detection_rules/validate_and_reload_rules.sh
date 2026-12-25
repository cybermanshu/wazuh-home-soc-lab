#!/bin/bash
# Run on: wazuh-siem (192.168.56.10)
# Purpose: Validate custom XML rules syntax and restart Wazuh Manager

echo "[*] Testing Wazuh rules configuration..."
sudo /var/ossec/bin/wazuh-analysisd -t

echo "[*] Restarting wazuh-manager..."
sudo systemctl restart wazuh-manager
sudo systemctl status wazuh-manager --no-pager
