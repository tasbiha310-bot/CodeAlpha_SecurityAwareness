# CodeAlpha_SecurityAwareness
🔐 Python Secure Coding Review

Project Overview

Python Secure Coding Review is a cybersecurity project developed to identify common security vulnerabilities in Python programs and demonstrate safer coding practices.

The project uses Bandit, a static code analysis tool, to scan Python source code and identify potentially insecure coding practices.

Project Objectives

- Identify common Python security vulnerabilities.
- Perform static code analysis using Bandit.
- Understand insecure coding practices.
- Apply secure coding improvements.
- Compare original and improved code.

Technologies Used

- Python
- Bandit
- Visual Studio Code

Security Issues Reviewed

The original sample program demonstrates:

1. Hardcoded passwords.
2. Unsafe use of "eval()".
3. Weak MD5 hashing.
4. Use of assert statements for validation.

Security Improvements

The improved program demonstrates:

- Environment variables for configuration instead of hardcoded credentials.
- Normal Python operations instead of "eval()".
- SHA-256 for general-purpose hashing.
- Explicit conditional validation instead of assertions.

Project Structure

CodeAlpha_SecureCodingReview/
│
├── sample_code.py
├── secure_code.py
├── bandit_report.txt
├── secure_report.txt
├── security_report.md
├── requirements.txt
└── README.md

Installation and Setup

1. Clone the repository

git clone YOUR_REPOSITORY_URL

2. Open the project directory

cd CodeAlpha_SecureCodingReview

3. Install dependencies

py -m pip install -r requirements.txt

4. Run the original sample program

py sample_code.py

5. Run the improved program

py secure_code.py

6. Perform security analysis

Scan the original code:

py -m bandit sample_code.py

Scan the improved code:

py -m bandit secure_code.py

Security Analysis Results

Program| Bandit Result
Original Code| 4 potential issues
Improved Code| No issues identified

These results reflect the scans performed during project development. A clean scan does not guarantee complete security.

Learning Outcomes

- Understanding Python security vulnerabilities.
- Using static analysis tools.
- Improving insecure code.
- Applying secure programming principles.
- Preparing security audit documentation.

Conclusion

This project demonstrates the importance of secure coding practices and how static analysis tools can help developers identify and improve potentially vulnerable code.

---

Developed by: Tasbiha

Internship: CodeAlpha Cyber Security Internship

Task: Task 3 – Secure Coding Review
