# Task 3: Secure Coding Review

## 1. Project Overview

This project reviews a Python-based Command-Line Student Records application to identify common security vulnerabilities.

## 2. Tools Used

- Python 3.13.2
- Bandit 1.9.4
- Manual Code Inspection
- Visual Studio Code

## 3. Initial Security Scan

The application was scanned using Bandit.

Command:
python -m bandit vulnerable_app.py

### Scan Results

- Total lines scanned: 29
- Total security issues: 2
- High severity: 0
- Medium severity: 1
- Low severity: 1

## 4. Identified Vulnerabilities

### Finding 1: Hardcoded Password

- Bandit ID: B105
- Severity: Low
- Location: vulnerable_app.py, line 3
- Issue: The admin password is directly stored in the source code.
- Risk: Anyone with access to the source code can discover the password.
- Recommendation: Store credentials securely outside the source code. Use proper password hashing and secure secret management.

### Finding 2: Possible SQL Injection

- Bandit ID: B608
- Severity: Medium
- Location: vulnerable_app.py, line 12
- Issue: User input is directly combined with an SQL query.
- Risk: An attacker could manipulate the query and access or modify database information.
- Recommendation: Use parameterized SQL queries instead of string concatenation.

## 5. Evidence

Task3_Bandit_Initial_Scan.png

## 6. Conclusion

The initial scan identified two security issues. Both require remediation to improve the security of the application.


## 7. Remediation and Final Scan

### Fix 1: SQL Injection
- Replaced unsafe SQL string concatenation with a parameterized query.
- Used the `?` placeholder to safely handle user input.
- Bandit no longer reports B608.

### Fix 2: Hardcoded Password
- Removed the hardcoded admin password.
- Used an environment variable to retrieve the password.
- Bandit no longer reports B105.

### Final Bandit Results

- High severity: 0
- Medium severity: 0
- Low severity: 0
- Total issues: 0

### Evidence
- Task3_Bandit_Initial_Scan.png
- Task3_Bandit_After_SQL_Fix.png
- Task3_Bandit_Final_Scan.png

## 8. Additional Safety Check

An additional check was added to the admin login function.

- The application checks whether the ADMIN_PASSWORD environment variable is configured.
- If it is missing, the application displays an error message.
- The function stops safely instead of continuing with an invalid configuration.

## 9. Final Verification

- Python syntax check passed using py_compile.
- Final Bandit scan completed successfully.
- No Bandit issues were identified.

## 10. Security Recommendations

- Never store passwords directly in source code.
- Use secure secret management.
- Store user passwords using a strong password-hashing algorithm.
- Always use parameterized SQL queries.
- Validate user input.
- Perform regular security reviews and testing.

## 11. Final Conclusion

The secure coding review identified two vulnerabilities in the original application. Both were fixed, and the final Bandit scan reported zero issues. The project demonstrates how manual inspection and static analysis can help improve application security.