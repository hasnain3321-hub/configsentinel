import json
from pathlib import Path
from collections import Counter
from html import escape

root = Path(__file__).resolve().parent.parent

def load_findings(filename):
    report = json.loads(
        (root / "reports" / filename).read_text()
    )

    results = report["Results"]
    expected = {
        "docker/Dockerfile",
        "kubernetes/deployment.yaml",
        "terraform/main.tf"
    }

    targets = {r["Target"] for r in results}

    if not expected.issubset(targets):
        raise ValueError("Incomplete scanner coverage")

    counts = Counter()
    findings = []

    for result in results:
        for item in result.get("Misconfigurations") or []:
            if (
                item.get("Status", "FAIL") == "FAIL"
                and item["Severity"] in ("HIGH", "CRITICAL")
            ):
                counts[result["Type"]] += 1
                findings.append(item)

    return counts, findings

before, baseline = load_findings("baseline-config.json")
after, remaining = load_findings("remediated-config.json")

total = len(baseline)
current = len(remaining)
resolved = total - current
reduction = resolved / total * 100 if total else 0

rows = ""

for name, key in [
    ("Docker", "dockerfile"),
    ("Kubernetes", "kubernetes"),
    ("Terraform / AWS", "terraform")
]:
    rows += f"""
    <tr>
      <td>{name}</td>
      <td class="red">{before[key]}</td>
      <td class="green">{after[key]}</td>
      <td>{before[key]-after[key]}</td>
    </tr>
    """

finding_rows = ""

for item in baseline:
    finding_rows += f"""
    <tr>
      <td>{escape(item["ID"])}</td>
      <td>{escape(item["Title"])}</td>
      <td class="red">{escape(item["Severity"])}</td>
    </tr>
    """

policy = "PASSED" if current == 0 else "BLOCKED"

page = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ConfigSentinel | Security Audit Center</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#0a1020;color:#e2e8f0;
font-family:Arial,sans-serif}
main{max-width:1450px;margin:auto;padding:28px}
header{display:flex;justify-content:space-between;
align-items:center;border-bottom:1px solid #29384d;
padding-bottom:18px;margin-bottom:24px}
h1{margin:0;font-size:32px;color:#38bdf8}
h2{font-size:18px;margin:0 0 18px}
p{color:#94a3b8}
.metrics{display:grid;grid-template-columns:repeat(4,1fr);
gap:15px;margin-bottom:18px}
.card{background:#152137;border:1px solid #29384d;
border-radius:12px;padding:20px}
.label{font-size:12px;color:#94a3b8;letter-spacing:1px}
.number{font-size:38px;font-weight:bold;margin:12px 0}
.green{color:#34d399}
.red{color:#f87171}
.blue{color:#38bdf8}
.columns{display:grid;grid-template-columns:1.2fr 1fr;
gap:18px;margin-bottom:18px}
table{width:100%;border-collapse:collapse}
td,th{padding:12px 8px;text-align:left;
border-bottom:1px solid #29384d;font-size:13px}
th{color:#94a3b8}
.stage{display:flex;justify-content:space-between;
padding:12px 0;border-bottom:1px solid #29384d}
.badge{padding:12px;background:#1e293b;border-radius:8px}
.ring{width:130px;height:130px;border:10px solid #38bdf8;
border-radius:50%;display:flex;align-items:center;
justify-content:center;font-size:28px;font-weight:bold;
margin:15px auto}
footer{text-align:center;padding:20px;color:#94a3b8}
a{color:#38bdf8;text-decoration:none}
@media(max-width:800px){
.metrics{grid-template-columns:repeat(2,1fr)}
.columns{grid-template-columns:1fr}
main{padding:12px}
}
</style>
</head>
<body>
<main>
<header>
<div>
<h1>⬡ ConfigSentinel</h1>
<p>AI-Assisted Infrastructure Security Audit Center</p>
</div>
<div class="badge">STATIC AUDIT: __POLICY__</div>
</header>

<section class="metrics">
<div class="card">
<div class="label">INITIAL FINDINGS</div>
<div class="number red">__TOTAL__</div>
HIGH + CRITICAL
</div>
<div class="card">
<div class="label">REMEDIATED</div>
<div class="number blue">__RESOLVED__</div>
Configuration improvements
</div>
<div class="card">
<div class="label">REMAINING</div>
<div class="number green">__CURRENT__</div>
HIGH + CRITICAL
</div>
<div class="card">
<div class="label">JENKINS CI</div>
<div class="number green" style="font-size:28px">SUCCESS</div>
Verified historical build
</div>
</section>

<section class="columns">
<div class="card">
<h2>Infrastructure Security Analytics</h2>
<table>
<tr>
<th>TECHNOLOGY</th><th>BEFORE</th>
<th>AFTER</th><th>RESOLVED</th>
</tr>
__ROWS__
</table>
<div class="ring">__REDUCTION__%</div>
<p style="text-align:center">Detected findings reduction</p>
</div>

<div class="card">
<h2>Security Verification Center</h2>
<div class="stage">AI-assisted analysis
<b class="green">VERIFIED</b></div>
<div class="stage">Trivy configuration rescan
<b class="green">PASSED</b></div>
<div class="stage">Negative security test
<b class="green">EXIT 42</b></div>
<div class="stage">Positive security test
<b class="green">EXIT 0</b></div>
<div class="stage">Local fail-closed test
<b class="green">PASSED</b></div>
<div class="stage">Jenkins pipeline
<b class="green">SUCCESS</b></div>
<p>Verified CI commit: 3693c0e</p>
<p>Audit date: 14 December 2026</p>
</div>
</section>

<div class="card">
<h2>Baseline Security Findings Registry</h2>
<table>
<tr><th>RULE ID</th><th>SECURITY FINDING</th>
<th>SEVERITY</th></tr>
__FINDINGS__
</table>
</div>

<footer>
<p>Audit metrics generated from Trivy JSON reports.</p>
<p>Historical snapshot, not live monitoring.
AI assistance was manual, not an integrated AI API.</p>
<p>Static audit only. No AWS resources deployed.</p>
<strong>Syed Muhammad Hasnain Abbas Naqvi</strong>
<p>100 Days DevOps Academy | Day 37</p>
<a href="https://github.com/hasnain3321-hub/configsentinel">
View GitHub Repository
</a>
</footer>
</main>
</body>
</html>
"""

for key, value in {
    "__TOTAL__": total,
    "__CURRENT__": current,
    "__RESOLVED__": resolved,
    "__REDUCTION__": f"{reduction:.0f}",
    "__POLICY__": policy,
    "__ROWS__": rows,
    "__FINDINGS__": finding_rows
}.items():
    page = page.replace(key, str(value))

(root / "app" / "index.html").write_text(page)

print(f"Baseline findings: {total}")
print(f"Remaining findings: {current}")
print(f"Reduction: {reduction:.2f}%")
print("PASS: Dashboard generated from JSON reports")
