# 🚀 Hybrid Test Automation Framework (Playwright + Python)

A professional, scalable test automation framework built from scratch using **Python, Playwright, and Pytest**. This project demonstrates a hybrid testing approach, covering both **UI (Frontend)** and **API (Backend)** automation using industry best practices.

## 🛠️ Tech Stack & Tools
- **Language:** Python 3.15
- **Automation Tool:** Playwright
- **Test Runner:** Pytest
- **Reporting:** pytest-html (Self-contained HTML reports)
- **CI/CD:** GitHub Actions
- **Design Pattern:** Page Object Model (POM)

## 📁 Framework Architecture
```text
├── .github/workflows/     # CI/CD pipeline for automated testing
├── pages/                 # Page Object Model (POM) classes
├── tests/                 # Test suites (UI, API, Data-Driven)
├── conftest.py            # Pytest fixtures (e.g., auto-login)
├── pytest.ini             # Pytest configuration and HTML reporting flags
└── report.html            # Generated test execution dashboard