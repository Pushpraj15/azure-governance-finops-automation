# 📊 Azure Governance, Security Audits & FinOps Automation

![PowerShell](https://img.shields.io/badge/PowerShell-7%2B-5391FE?style=for-the-badge&logo=powershell&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Azure Policy](https://img.shields.io/badge/Azure_Policy-Governance-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)

Production-ready **Azure Policy** definitions and **PowerShell / Python** automation runbooks for multi-region governance, Key Vault secret monitoring, Public IP auditing, and Power BI observability feeds.

## 🔄 Governance & FinOps Flow

```mermaid
flowchart LR
    Pol[Azure Policy] --> Audit[Public IP & NSG Audit]
    KV[Azure Key Vault] --> Exp[Expiry Monitor]
    Audit --> PBI[Power BI / Observability]
    Exp --> PBI
```

## 📁 Repository Structure

```text
azure-governance-finops-automation/
├── policies/
│   └── deny-unapproved-regions.json
├── runbooks/
│   ├── audit_public_ips.ps1
│   └── keyvault_expiry_monitor.py
├── .gitignore
├── LICENSE
└── README.md
```

## 🚀 Quick Start

```bash
python runbooks/keyvault_expiry_monitor.py
```
