#!/bin/bash
# Run on: wazuh-siem (192.168.56.10)
# Purpose: Verify active agents connected to the Wazuh Manager

echo "[*] Checking connected Wazuh Agents..."
sudo /var/ossec/bin/agent_control -l
