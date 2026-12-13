# ConfigSentinel

## AI-Assisted Configuration Security Auditor

ConfigSentinel is a DevSecOps portfolio project
that detects insecure infrastructure configurations
before deployment.

## Technology Stack

- Linux / WSL2
- Bash
- Python
- Docker
- Kubernetes
- Terraform
- AWS configuration examples
- Trivy
- Jenkins
- Git and GitHub
- ChatGPT-assisted security analysis

## Verified Static Audit Results

| Technology | Before | After |
|---|---:|---:|
| Dockerfile | 1 | 0 |
| Kubernetes | 5 | 0 |
| Terraform | 6 | 0 |
| Total | 12 | 0 |

100% reduction in detected HIGH and CRITICAL
configuration security findings.

## Security Gate Policy

- Exit 0: Security policy passed.
- Exit 42: Security findings detected.
- Other nonzero exit: Error; release blocked.

## Local Tests

    bash scripts/security-gate.sh docs/insecure-baseline
    bash scripts/security-gate.sh configs

## AI Assistance

ChatGPT was used to analyze actual scanner findings
and recommend configuration improvements.

Recommendations were independently verified
using Trivy rescanning.

No external AI API is integrated.

## Limitations

This project performs static configuration auditing.

The intentionally insecure baseline is for
security testing only. Never deploy it.

No AWS resources have been provisioned.

Runtime compatibility and Terraform deployment
validation are outside the current audit scope.

Zero HIGH and CRITICAL findings do not guarantee
complete infrastructure security.

## Author

Syed Muhammad Hasnain Abbas Naqvi

100 Days DevOps Academy
Day 37 - DevSecOps with AI Assistance

## Security Dashboard

A professional Nginx dashboard generated using Python
and actual Trivy JSON security reports.

Features:
- Before and after security analytics
- Infrastructure security findings registry
- AI-assisted remediation verification
- Historical Jenkins pipeline results
- Docker image vulnerability scanning

## Verified Results

- Initial HIGH findings: 12
- Remaining HIGH/CRITICAL findings: 0
- Detected findings reduction: 100%
- Local security tests: 3/3 passed
- Jenkins pipeline: SUCCESS

The dashboard represents a historical audit snapshot,
not live infrastructure monitoring.
