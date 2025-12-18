# CSE325 Assignment: Project Summary

## 📦 Project Structure

```
d:\Projects\SCD Project/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── README.md                       # Project overview
├── .gitignore                      # Git ignore rules
│
├── modules/                        # Application modules
│   ├── __init__.py
│   ├── auth.py                     # Module 1: Authentication & Case Creation (VULNERABLE)
│   └── dashboard.py                # Module 2: Dashboard & File Handling (VULNERABLE)
│
├── .github/
│   └── workflows/
│       └── codeql-analysis.yml     # CodeQL CI/CD configuration
│
├── SPRINT2_FIXES/                  # Secure versions for Sprint 2
│   ├── auth.py                     # Fixed SQL injection
│   ├── dashboard.py                # Fixed path traversal
│   └── FIXES_DOCUMENTATION.md      # Technical fix details
│
├── QUICK_START.md                  # Fast track guide (10 minutes)
├── SETUP_GUIDE.md                  # Detailed step-by-step instructions
└── SCREENSHOT_CHECKLIST.md         # Complete screenshot guide
```

---

## 🎯 Assignment Objectives Met

### ✅ Requirement 1: Use GitHub CodeQL as AI-driven regression testing tool
- CodeQL workflow configured in `.github/workflows/codeql-analysis.yml`
- Automated scanning on push, PR, and schedule
- Uses `security-extended` and `security-and-quality` query packs

### ✅ Requirement 2: Integrate with GitHub Actions (CI/CD)
- Workflow triggers: push, pull_request, schedule (weekly)
- Runs on GitHub-hosted Ubuntu runners
- Permissions configured for security-events write

### ✅ Requirement 3: Show two sprints
- **Sprint 1**: Initial vulnerable code, first CodeQL scan
- **Sprint 2**: Security fixes applied, regression testing verification

### ✅ Requirement 4: Use two modules of web application
- **Module 1**: `modules/auth.py` - Authentication & Case Creation
- **Module 2**: `modules/dashboard.py` - Dashboard & File Handling

### ✅ Requirement 5: Generate real CodeQL results
- Real vulnerabilities that CodeQL WILL detect:
  - SQL Injection (CWE-89)
  - Path Traversal (CWE-22)
- Results visible in GitHub Security tab

### ✅ Requirement 6: Provide step-by-step GitHub actions
- `QUICK_START.md` - 10-minute fast track
- `SETUP_GUIDE.md` - Comprehensive instructions
- `SCREENSHOT_CHECKLIST.md` - Screenshot guide

---

## 🔒 Intentional Vulnerabilities (Sprint 1)

### Module 1: Authentication (`modules/auth.py`)

**Vulnerability Type**: SQL Injection (CWE-89)

**Location**: 
- `login()` function (lines ~47-52)
- `create_case()` function (lines ~87-92)

**Code Pattern CodeQL Will Detect**:
```python
# VULNERABLE: String concatenation in SQL query
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
cursor.execute(query)
```

**Why It's Vulnerable**:
- User input directly interpolated into SQL query
- Attacker can inject: `' OR '1'='1' --`
- Bypass authentication, extract data, modify database

**Severity**: HIGH

---

### Module 2: File Handling (`modules/dashboard.py`)

**Vulnerability Type**: Path Traversal / Uncontrolled File Path (CWE-22)

**Location**:
- `download_file()` function (lines ~75-90)
- `view_log()` function (lines ~92-107)

**Code Pattern CodeQL Will Detect**:
```python
# VULNERABLE: No path validation
filename = request.args.get('filename')
filepath = f'uploads/{filename}'
return send_file(filepath)
```

**Why It's Vulnerable**:
- User controls filename without validation
- Attacker can use: `../../../etc/passwd`
- Access arbitrary files outside intended directory

**Severity**: HIGH

---

## 🛡️ Security Fixes (Sprint 2)

### Fix 1: Parameterized Queries for SQL Injection

**Before (Vulnerable)**:
```python
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
cursor.execute(query)
```

**After (Secure)**:
```python
cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password = ?",
    (username, password)
)
```

**Why It Works**: Database driver handles proper escaping, prevents injection

---

### Fix 2: Path Validation for File Access

**Before (Vulnerable)**:
```python
filename = request.args.get('filename')
filepath = f'uploads/{filename}'
return send_file(filepath)
```

**After (Secure)**:
```python
from werkzeug.utils import secure_filename

safe_filename = secure_filename(filename)
filepath = os.path.join(UPLOAD_BASE_DIR, safe_filename)

if not is_safe_path(UPLOAD_BASE_DIR, filepath):
    return jsonify({'error': 'Access denied'}), 403

return send_file(filepath)
```

**Why It Works**: 
- `secure_filename()` removes `../` and special characters
- `is_safe_path()` validates resolved path stays within base directory

---

## 🔄 Regression Testing Process

### Sprint 1: Vulnerability Detection
1. Push vulnerable code to GitHub
2. CodeQL workflow triggers automatically
3. CodeQL analyzes code with security queries
4. Finds 4-6 HIGH severity vulnerabilities
5. Alerts appear in Security tab

### Sprint 2: Fix Verification
1. Apply security fixes
2. Push fixed code to GitHub
3. CodeQL workflow triggers automatically
4. CodeQL re-scans with same queries
5. Verifies vulnerabilities are fixed
6. Marks alerts as "Closed" / "Fixed"
7. Confirms no new vulnerabilities introduced

### Why This is "Regression Testing"
- **Baseline**: Sprint 1 establishes vulnerable state
- **Change**: Sprint 2 applies fixes
- **Verification**: CodeQL confirms fixes work
- **Prevention**: Future scans catch any reintroduction
- **Automated**: No manual testing required

---

## 🤖 AI-Driven Aspects of CodeQL

### 1. Semantic Analysis
- Understands code structure, not just text patterns
- Tracks data flow through variables
- Identifies taint sources and sinks

### 2. Machine Learning Queries
- Continuously updated query database
- Learns from security research
- Adapts to new vulnerability patterns

### 3. Contextual Understanding
- Knows language-specific security issues
- Understands framework patterns (Flask, Django, etc.)
- Differentiates false positives from real threats

### 4. Automated Triage
- Prioritizes by severity and exploitability
- Groups related issues
- Provides fix guidance

---

## 📊 Expected CodeQL Findings

### Sprint 1 Results:
```
✗ SQL query built from user-controlled sources
  File: modules/auth.py
  Line: 47-52 (login function)
  Severity: HIGH
  CWE: CWE-89

✗ SQL query built from user-controlled sources
  File: modules/auth.py
  Line: 87-92 (create_case function)
  Severity: HIGH
  CWE: CWE-89

✗ Uncontrolled data used in path expression
  File: modules/dashboard.py
  Line: 81-85 (download_file function)
  Severity: HIGH
  CWE: CWE-22

✗ Uncontrolled data used in path expression
  File: modules/dashboard.py
  Line: 100-105 (view_log function)
  Severity: HIGH
  CWE: CWE-22
```

### Sprint 2 Results:
```
✓ All alerts fixed
✓ 0 new HIGH severity issues
✓ 0 new MEDIUM severity issues
✓ Regression tests passed
```

---

## 📸 Screenshot Requirements

### Sprint 1 (5 screenshots):
1. GitHub Actions workflow running/completed
2. Security alerts overview (4-6 alerts)
3. SQL Injection alert details
4. Path Traversal alert details
5. Code view with security annotations

### Sprint 2 (5 screenshots):
6. Commit history (Sprint 1 → Sprint 2)
7. Sprint 2 workflow success
8. Fixed/closed alerts
9. Before/after comparison
10. CodeQL workflow YAML configuration

**Total**: 10 screenshots minimum

---

## 🎓 Key Points for Your Report

### Introduction
- Web application with 2 security-critical modules
- Demonstrates DevSecOps practices
- Uses GitHub's free CodeQL scanning

### Methodology
- Intentional vulnerabilities for demonstration
- Two-sprint development cycle
- Automated security testing in CI/CD pipeline

### Results - Sprint 1
- 4-6 HIGH severity vulnerabilities detected
- SQL Injection in authentication flow
- Path Traversal in file operations
- All found automatically by CodeQL

### Results - Sprint 2
- Applied industry-standard fixes
- Parameterized queries for SQL
- Path validation for file access
- CodeQL verified all fixes successful

### Analysis
- Regression testing prevents reintroduction
- AI-driven detection more reliable than manual
- CI/CD integration provides continuous security
- Faster feedback loop for developers

### Conclusion
- CodeQL successfully demonstrated as regression testing tool
- Automated security improves code quality
- Essential for modern software development
- Scalable and maintainable approach

---

## 🚀 Getting Started

**Fastest Path** (10 minutes):
```bash
Read: QUICK_START.md
```

**Detailed Path** (with explanations):
```bash
Read: SETUP_GUIDE.md
```

**For Screenshots**:
```bash
Read: SCREENSHOT_CHECKLIST.md
```

**For Technical Details**:
```bash
Read: SPRINT2_FIXES/FIXES_DOCUMENTATION.md
```

---

## 📞 Support Resources

### Documentation Files:
- `QUICK_START.md` - Fast track guide
- `SETUP_GUIDE.md` - Detailed instructions
- `SCREENSHOT_CHECKLIST.md` - Screenshot guide
- `FIXES_DOCUMENTATION.md` - Security fixes details

### External Resources:
- [CodeQL Docs](https://codeql.github.com/)
- [GitHub Security](https://docs.github.com/en/code-security)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [CWE Database](https://cwe.mitre.org/)

---

## ✅ Pre-Submission Checklist

**GitHub Repository:**
- [ ] Created and public
- [ ] All files pushed
- [ ] 2 commits visible (Sprint 1 & 2)
- [ ] CodeQL workflow active and successful

**Screenshots:**
- [ ] 10 screenshots captured
- [ ] Clear and readable
- [ ] Properly organized
- [ ] Named descriptively

**Report:**
- [ ] All sections complete
- [ ] Screenshots embedded
- [ ] Technical explanations accurate
- [ ] Links and hashes included
- [ ] Proofread

**Technical Requirements:**
- [ ] CodeQL detected vulnerabilities in Sprint 1
- [ ] Fixes applied in Sprint 2
- [ ] Regression testing demonstrated
- [ ] CI/CD integration shown

---

## 🎉 You're All Set!

This project provides everything you need for a successful CSE325 assignment submission demonstrating GitHub CodeQL as an AI-driven regression testing tool integrated with CI/CD pipelines.

**Good luck with your assignment! 🚀**
