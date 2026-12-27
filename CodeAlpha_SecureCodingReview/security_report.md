Python Secure Coding Review – Security Audit Report

1. Project Overview

This project demonstrates the identification and improvement of common Python security vulnerabilities using manual code review and the Bandit static analysis tool.

2. Tools and Technologies

- Python 3
- Bandit
- Visual Studio Code
- Static Application Security Testing (SAST)

3. Initial Security Analysis

The original program ("sample_code.py") was intentionally designed with insecure coding practices to demonstrate vulnerability detection.

Bandit identified four potential security issues:

Security Finding| Description| Severity
Hardcoded Password| Password stored directly in source code| Low
Use of eval()| Potentially unsafe expression execution| Medium
MD5 Hashing| Outdated hashing algorithm| Low
Assert Validation| Assertions are unsuitable for essential runtime validation| High

4. Security Improvements

The improved program ("secure_code.py") includes the following changes:

1. Replaced hardcoded credentials with environment-variable configuration.
2. Removed "eval()" and used normal Python operations.
3. Replaced MD5 with SHA-256 for general-purpose hashing.
4. Replaced assert statements with explicit conditional validation.

Note: SHA-256 is not a password-storage algorithm. Password storage requires a dedicated password-hashing method.

5. Final Security Scan

The improved program was scanned again using Bandit.

Command used:

py -m bandit secure_code.py

Result: No issues identified.

This indicates that Bandit did not detect any security issues in the improved file under its configured checks.

6. Conclusion

This project provided practical experience in Python security auditing, vulnerability identification, static code analysis, and secure coding practices.

It demonstrates how security weaknesses can be identified and addressed through code improvements.

7. Internship Information

Internship: CodeAlpha Cyber Security Internship

Task: Task 3 – Secure Coding Review

Language: Python