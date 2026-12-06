# Enterprise FinOps & Tagging Governance Strategy

## Mandatory Resource Tags
Every Azure resource deployed across `dev`, `uat`, and `prod` subscriptions must include:
- `CostCenter` (e.g., `CC-4010-CLOUD`)
- `Environment` (`dev` | `uat` | `prod`)
- `Owner` (Team DL or Technical Lead email)
- `DataClassification` (`Public` | `Internal` | `Confidential` | `Restricted`)

## Automated Guardrails
1. **Preventive**: Azure Policy (`deny-unapproved-regions.json`) blocks deployments outside `centralindia` and `eastus`.
2. **Detective**: PowerShell runbooks (`audit_public_ips.ps1`, `keyvault_expiry_monitor.ps1`) run daily via Azure Automation to flag orphaned Public IPs and expiring secrets.
