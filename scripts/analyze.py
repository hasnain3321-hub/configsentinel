import json
import sys
from collections import Counter

path = sys.argv[1]

with open(path) as f:
    report = json.load(f)

counts = Counter()
categories = Counter()

print("\nCONFIGSENTINEL SECURITY AUDIT")
print("=" * 60)

for result in report.get("Results", []):
    target = result.get("Target", "Unknown")
    findings = result.get("Misconfigurations") or []

    print(f"\nTarget: {target}")
    print(f"Findings: {len(findings)}")

    for item in findings:
        severity = item.get("Severity", "UNKNOWN")
        counts[severity] += 1
        categories[result.get("Type", "unknown")] += 1

        print(
            f"[{severity}] "
            f"{item.get('ID', 'N/A')} - "
            f"{item.get('Title', 'Unknown')}"
        )

print("\n===== SEVERITY SUMMARY =====")

for severity in ["HIGH", "CRITICAL"]:
    print(f"{severity}: {counts[severity]}")

print(f"TOTAL: {sum(counts.values())}")

print("\n===== CATEGORY SUMMARY =====")

for category, count in categories.items():
    print(f"{category}: {count}")

if counts["HIGH"] or counts["CRITICAL"]:
    print("\nSECURITY POLICY: VIOLATED")
else:
    print("\nSECURITY POLICY: NO HIGH/CRITICAL FINDINGS")
