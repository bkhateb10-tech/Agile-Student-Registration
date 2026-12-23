# SonarQube Code Quality Analysis Report

## 1. Project Information
- Project: Agile Student Registration
- Platform: GitHub
- Analysis Tool: SonarQube Cloud
- Branch: main

## 2. Initial Analysis
SonarQube Cloud was used to analyze the project and identify security issues.

Initial analysis results:
- Lines of Code: 138
- Security Issues: 2
- Reliability Issues: 0
- Maintainability Rating: A

## 3. Identified Security Issues

**Issue 1: Unsafe Dependency Installation**

The GitHub Actions workflow used pip installation without restricting installation to binary packages.

File: `.github/workflows/tests.yml`

**Issue 2: Unlocked Dependency Versions**

The project used dependency version specifications that did not lock the resolved package version.

File: `requirements.txt`

## 4. Improvement Attempts
An update was attempted in the GitHub Actions workflow to restrict package installation to binary distributions.

However, the automated workflow failed during dependency installation because no compatible binary distribution was found for the specified requirements.

The second issue was identified and investigated but has not yet been fully resolved.

## 5. Conclusion
SonarQube Cloud helped identify security-related weaknesses in the project. The findings provide a basis for improving dependency management and software security.

Further testing and verification are required to confirm successful fixes.
