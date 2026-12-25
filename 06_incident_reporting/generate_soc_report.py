#!/usr/bin/env python3
"""
Home SOC Incident Report Generator
Reads Wazuh alerts.json (default: /var/ossec/logs/alerts/alerts.json)
and outputs a clean Markdown incident summary report.
"""

import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

ALERTS_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/var/ossec/logs/alerts/alerts.json")
OUTPUT_FILE = Path("soc_incident_report.md")


def load_alerts(path: Path):
    alerts = []
    if not path.exists():
        print(f"[!] Alerts file not found: {path}")
        print("[*] Tip: Run on wazuh-siem or pass a local alerts.json path as an argument.")
        return alerts
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                alerts.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return alerts


def generate_report(alerts):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rule_counts = Counter()
    src_ip_counts = Counter()
    level_counts = Counter()
    custom_alerts = []

    for a in alerts:
        rule = a.get("rule", {})
        rid = str(rule.get("id", "unknown"))
        desc = rule.get("description", "No description")
        level = rule.get("level", 0)
        rule_counts[(rid, desc, level)] += 1
        level_counts[level] += 1

        src_ip = a.get("data", {}).get("srcip")
        if src_ip:
            src_ip_counts[src_ip] += 1

        if rid.startswith("1000"):
            custom_alerts.append({
                "timestamp": a.get("timestamp", ""),
                "rule_id": rid,
                "level": level,
                "description": desc,
                "agent": a.get("agent", {}).get("name", "unknown"),
                "srcip": src_ip or "N/A",
            })

    lines = [
        "# Home SOC — Automated Incident Report",
        f"**Generated:** {now}",
        f"**Source File:** `{ALERTS_FILE}`",
        f"**Total Alerts Analyzed:** {len(alerts)}",
        "",
        "## 1. Top Source IPs",
        "| Source IP | Alert Count |",
        "| :--- | :--- |",
    ]
    for ip, count in src_ip_counts.most_common(10):
        lines.append(f"| `{ip}` | {count} |")
    if not src_ip_counts:
        lines.append("| None recorded | 0 |")

    lines.extend([
        "",
        "## 2. Top Triggered Rules",
        "| Rule ID | Severity | Description | Count |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for (rid, desc, level), count in rule_counts.most_common(10):
        lines.append(f"| `{rid}` | {level} | {desc} | {count} |")

    lines.extend([
        "",
        "## 3. Custom Home-SOC Rule Alerts (1000xx)",
        "| Timestamp | Rule ID | Severity | Agent | Source IP | Description |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    for ca in custom_alerts[-25:]:
        lines.append(
            f"| {ca['timestamp']} | `{ca['rule_id']}` | {ca['level']} | {ca['agent']} | `{ca['srcip']}` | {ca['description']} |"
        )
    if not custom_alerts:
        lines.append("| - | - | - | - | - | No custom alerts triggered |")

    OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[+] Report written to {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    data = load_alerts(ALERTS_FILE)
    generate_report(data)
