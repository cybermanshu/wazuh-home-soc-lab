#!/bin/bash
# Run on: ubuntu-ep (192.168.56.20)
# Purpose: Safely simulate local events to test Rules 100030, 100040, and 100050

echo "=== Rule 100030: Privilege Escalation (Sudo to Shell) ==="
echo "Run manually: sudo /bin/bash  (then type 'exit')"

echo "=== Rule 100040: Listening Port Change ==="
echo "Starting a temporary HTTP server on port 8080 for 65 seconds..."
python3 -m http.server 8080 &
SERVER_PID=$!
sleep 65
kill $SERVER_PID

echo "=== Rule 100050: Account Creation ==="
echo "Creating and cleaning up a test user (testbackdoor)..."
sudo adduser --disabled-password --gecos "" testbackdoor
sudo deluser --remove-home testbackdoor
