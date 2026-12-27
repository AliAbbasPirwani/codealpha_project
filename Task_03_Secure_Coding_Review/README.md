# Task 3: Secure Coding Review

## Project Overview
This project performs a security review of a Python-based Student Records application. The purpose is to identify common coding vulnerabilities, fix them, and verify the improvements.

## Language and Tools
- Python 3.13.2
- Bandit 1.9.4
- Visual Studio Code
- Manual Code Inspection

## Vulnerabilities Identified
1. Hardcoded Password (B105)
2. Possible SQL Injection (B608)

## Security Improvements
- Replaced unsafe SQL query construction with parameterized queries.
- Removed the hardcoded password.
- Used an environment variable for the admin password.
- Added a check for missing password configuration.

## Testing
- Python syntax check passed.
- Admin login safety test passed.
- Configured admin login test passed.
- Final Bandit scan reported zero issues.

## Project Files
- vulnerable_app.py
- Security_Review_Report.md
- Task3_Bandit_Initial_Scan.png
- Task3_Bandit_After_SQL_Fix.png
- Task3_Bandit_Final_Scan.png
- Task3_Bandit_Final_Verification.png
- Task3_Admin_Login_Safety_Test.png
- Task3_Admin_Login_Success_Test.png

## Conclusion
The project demonstrates how manual code inspection and static analysis can identify and help fix common security vulnerabilities in Python applications.
