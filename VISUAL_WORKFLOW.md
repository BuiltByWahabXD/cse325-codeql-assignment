# 🎯 CSE325 Assignment - Visual Workflow

## Complete Project Workflow Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                         YOUR LOCAL MACHINE                            │
│                    d:\Projects\SCD Project\                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  📁 app.py              (Flask main application)                     │
│  📁 requirements.txt    (Dependencies)                               │
│  📁 .gitignore          (Git ignore rules)                           │
│  📁 test_app.py         (Local testing)                              │
│                                                                       │
│  📂 modules/                                                         │
│     ├── auth.py          ❌ SQL Injection (Sprint 1)                │
│     └── dashboard.py     ❌ Path Traversal (Sprint 1)               │
│                                                                       │
│  📂 .github/workflows/                                               │
│     └── codeql-analysis.yml  (CI/CD Configuration)                  │
│                                                                       │
│  📂 SPRINT2_FIXES/                                                   │
│     ├── auth.py          ✅ SQL Injection FIXED                     │
│     ├── dashboard.py     ✅ Path Traversal FIXED                    │
│     └── FIXES_DOCUMENTATION.md                                      │
│                                                                       │
│  📂 Documentation/                                                   │
│     ├── INDEX.md, README.md, QUICK_START.md                         │
│     ├── SETUP_GUIDE.md, GITHUB_ACTIONS_GUIDE.md                    │
│     ├── SCREENSHOT_CHECKLIST.md, PROJECT_SUMMARY.md                │
│     └── VISUAL_WORKFLOW.md (this file)                              │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
                               │
                               │ git push
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│                          GITHUB REPOSITORY                            │
│              YOUR_USERNAME/cse325-codeql-assignment                   │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  📊 Code Tab          (Source code view)                             │
│  🔄 Actions Tab       (CI/CD workflows)                              │
│  🛡️  Security Tab      (CodeQL alerts)                              │
│  ⚙️  Settings Tab      (Repository configuration)                    │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

## Sprint 1 Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│                             SPRINT 1                                 │
│                    Initial Development (Vulnerable)                  │
└─────────────────────────────────────────────────────────────────────┘

STEP 1: Local Development
┌────────────────────────────────────────┐
│  Developer writes code                 │
│  - Authentication module (auth.py)     │
│  - Dashboard module (dashboard.py)     │
│  ❌ Contains SQL Injection             │
│  ❌ Contains Path Traversal            │
└────────────────────────────────────────┘
                │
                │ git add . && git commit
                ▼
┌────────────────────────────────────────┐
│  Local Git Commit                      │
│  "Sprint 1: Initial implementation"    │
└────────────────────────────────────────┘
                │
                │ git push origin main
                ▼
┌────────────────────────────────────────┐
│  GitHub Repository Updated             │
│  New commit on main branch             │
└────────────────────────────────────────┘
                │
                │ Automatic trigger
                ▼
┌────────────────────────────────────────┐
│  GitHub Actions Workflow Starts        │
│  📸 SCREENSHOT #1: Actions tab         │
│                                        │
│  Steps:                                │
│  1. ✅ Checkout code                   │
│  2. ✅ Initialize CodeQL               │
│  3. ✅ Build application               │
│  4. ✅ Analyze code                    │
└────────────────────────────────────────┘
                │
                │ Analysis complete (2-5 min)
                ▼
┌────────────────────────────────────────┐
│  CodeQL Security Analysis Results      │
│  📸 SCREENSHOT #2: Alerts overview     │
│                                        │
│  Found: 4-6 HIGH severity issues       │
│  - SQL Injection × 2                   │
│  - Path Traversal × 2-3                │
└────────────────────────────────────────┘
                │
                ▼
┌────────────────────────────────────────┐
│  Security Tab → Code Scanning          │
│  📸 SCREENSHOT #3: SQL injection       │
│  📸 SCREENSHOT #4: Path traversal      │
│  📸 SCREENSHOT #5: Code annotations    │
└────────────────────────────────────────┘
```

---

## Sprint 2 Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│                             SPRINT 2                                 │
│                  Security Fixes & Regression Testing                 │
└─────────────────────────────────────────────────────────────────────┘

STEP 1: Apply Security Fixes
┌────────────────────────────────────────┐
│  Copy fixed files:                     │
│  SPRINT2_FIXES/auth.py → modules/      │
│  SPRINT2_FIXES/dashboard.py → modules/ │
│                                        │
│  ✅ Fixed SQL Injection                │
│  ✅ Fixed Path Traversal               │
└────────────────────────────────────────┘
                │
                │ git add . && git commit
                ▼
┌────────────────────────────────────────┐
│  Local Git Commit                      │
│  "Sprint 2: Fixed vulnerabilities"     │
│  📸 SCREENSHOT #6: Commit history      │
└────────────────────────────────────────┘
                │
                │ git push origin main
                ▼
┌────────────────────────────────────────┐
│  GitHub Repository Updated             │
│  New commit on main branch             │
└────────────────────────────────────────┘
                │
                │ Automatic trigger (regression test)
                ▼
┌────────────────────────────────────────┐
│  GitHub Actions Workflow Starts        │
│  📸 SCREENSHOT #7: Sprint 2 workflow   │
│                                        │
│  Steps:                                │
│  1. ✅ Checkout code (fixed version)   │
│  2. ✅ Initialize CodeQL               │
│  3. ✅ Build application               │
│  4. ✅ Analyze code (regression)       │
└────────────────────────────────────────┘
                │
                │ Re-analysis complete (2-5 min)
                ▼
┌────────────────────────────────────────┐
│  CodeQL Regression Test Results        │
│  📸 SCREENSHOT #8: Fixed alerts        │
│                                        │
│  Status: ALL ISSUES RESOLVED ✅        │
│  - SQL Injection: FIXED                │
│  - Path Traversal: FIXED               │
│  - No new vulnerabilities              │
└────────────────────────────────────────┘
                │
                ▼
┌────────────────────────────────────────┐
│  Security Tab → Code Scanning          │
│  📸 SCREENSHOT #9: Before/after        │
│  📸 SCREENSHOT #10: Workflow config    │
│                                        │
│  Sprint 1: 4-6 open alerts             │
│  Sprint 2: 0 open alerts ✅            │
└────────────────────────────────────────┘
```

---

## CodeQL Analysis Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│                    How CodeQL Analyzes Your Code                     │
└─────────────────────────────────────────────────────────────────────┘

1. SOURCE CODE (Python)
   ┌───────────────────────────┐
   │  def login():             │
   │    username = request.get │
   │    query = f"SELECT * ... │  ← User input in SQL
   │    cursor.execute(query)  │
   └───────────────────────────┘
                │
                │ CodeQL extraction
                ▼
2. CODE DATABASE (Semantic Model)
   ┌───────────────────────────┐
   │  - Abstract Syntax Tree   │
   │  - Data flow graph        │
   │  - Control flow graph     │
   │  - Call graph             │
   └───────────────────────────┘
                │
                │ Query execution
                ▼
3. SECURITY QUERIES
   ┌───────────────────────────┐
   │  Query: py/sql-injection  │
   │  Pattern:                 │
   │   - User input source     │
   │   - SQL execution sink    │
   │   - No sanitization       │
   └───────────────────────────┘
                │
                │ Pattern matching
                ▼
4. VULNERABILITY DETECTION
   ┌───────────────────────────┐
   │  ❌ ALERT: SQL Injection  │
   │  Severity: HIGH           │
   │  CWE-89                   │
   │  Line: 47-52              │
   │  Path: modules/auth.py    │
   └───────────────────────────┘
                │
                │ Results upload
                ▼
5. GITHUB SECURITY TAB
   ┌───────────────────────────┐
   │  Security alert created   │
   │  Developer notified       │
   │  Recommendation provided  │
   └───────────────────────────┘
```

---

## Module Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                      Application Architecture                        │
└─────────────────────────────────────────────────────────────────────┘

                    ┌──────────────┐
                    │  Flask App   │
                    │   (app.py)   │
                    └──────┬───────┘
                           │
                ┌──────────┴──────────┐
                │                     │
                ▼                     ▼
    ┌───────────────────┐  ┌─────────────────────┐
    │   MODULE 1        │  │   MODULE 2          │
    │   Authentication  │  │   Dashboard         │
    │   & Case Creation │  │   & File Handling   │
    ├───────────────────┤  ├─────────────────────┤
    │  auth.py          │  │  dashboard.py       │
    ├───────────────────┤  ├─────────────────────┤
    │                   │  │                     │
    │  Sprint 1:        │  │  Sprint 1:          │
    │  ❌ SQL Injection │  │  ❌ Path Traversal  │
    │  - login()        │  │  - download_file()  │
    │  - create_case()  │  │  - view_log()       │
    │                   │  │                     │
    │  Sprint 2:        │  │  Sprint 2:          │
    │  ✅ Parameterized │  │  ✅ Path validation │
    │     queries       │  │  ✅ secure_filename │
    │                   │  │  ✅ is_safe_path()  │
    └───────────────────┘  └─────────────────────┘
                │                     │
                └──────────┬──────────┘
                           ▼
                    ┌──────────────┐
                    │   SQLite     │
                    │   Database   │
                    │  (cases.db)  │
                    └──────────────┘
```

---

## Security Vulnerability Details

```
┌─────────────────────────────────────────────────────────────────────┐
│                    VULNERABILITY #1: SQL Injection                   │
└─────────────────────────────────────────────────────────────────────┘

VULNERABLE CODE (Sprint 1):
┌────────────────────────────────────────────────────────────────┐
│ username = request.form.get('username')                        │
│ password = request.form.get('password')                        │
│                                                                │
│ query = f"SELECT * FROM users WHERE username = '{username}'"  │
│         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^   │
│         Direct string interpolation = VULNERABILITY           │
│                                                                │
│ cursor.execute(query)  ← Executes attacker-controlled SQL     │
└────────────────────────────────────────────────────────────────┘

ATTACK SCENARIO:
┌────────────────────────────────────────────────────────────────┐
│ Attacker input:                                                │
│   username: ' OR '1'='1' --                                    │
│   password: anything                                           │
│                                                                │
│ Resulting query:                                               │
│   SELECT * FROM users WHERE username = '' OR '1'='1' --'      │
│                                             ^^^^^^^^^^^        │
│                                             Always true!       │
│                                                                │
│ Result: Authentication bypassed! ⚠️                            │
└────────────────────────────────────────────────────────────────┘

FIXED CODE (Sprint 2):
┌────────────────────────────────────────────────────────────────┐
│ cursor.execute(                                                │
│     "SELECT * FROM users WHERE username = ? AND password = ?", │
│                                           ^                ^   │
│                                    Placeholders prevent SQL   │
│     (username, password)  ← Safely bound parameters           │
│ )                                                              │
│                                                                │
│ Database driver escapes special characters automatically      │
└────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                 VULNERABILITY #2: Path Traversal                     │
└─────────────────────────────────────────────────────────────────────┘

VULNERABLE CODE (Sprint 1):
┌────────────────────────────────────────────────────────────────┐
│ filename = request.args.get('filename')                        │
│ filepath = f'uploads/{filename}'                               │
│            ^^^^^^^^^^^^^^^^^^^^                                │
│            No validation of user input!                        │
│                                                                │
│ return send_file(filepath)  ← Serves ANY file!                │
└────────────────────────────────────────────────────────────────┘

ATTACK SCENARIO:
┌────────────────────────────────────────────────────────────────┐
│ Attacker URL:                                                  │
│   /download?filename=../../../etc/passwd                       │
│                      ^^^^^^^^^^^^^^^^                          │
│                      Directory traversal                       │
│                                                                │
│ Resulting path:                                                │
│   uploads/../../../etc/passwd                                  │
│   → /etc/passwd  ⚠️                                            │
│                                                                │
│ Result: System files exposed!                                  │
└────────────────────────────────────────────────────────────────┘

FIXED CODE (Sprint 2):
┌────────────────────────────────────────────────────────────────┐
│ from werkzeug.utils import secure_filename                     │
│                                                                │
│ filename = request.args.get('filename')                        │
│ safe_filename = secure_filename(filename)  ← Removes ../      │
│                                                                │
│ filepath = os.path.join(UPLOAD_BASE_DIR, safe_filename)       │
│                                                                │
│ if not is_safe_path(UPLOAD_BASE_DIR, filepath):  ← Validates │
│     return error                                               │
│                                                                │
│ return send_file(filepath)  ← Only serves safe files         │
└────────────────────────────────────────────────────────────────┘
```

---

## Timeline Visualization

```
┌─────────────────────────────────────────────────────────────────────┐
│                      Project Timeline                                │
└─────────────────────────────────────────────────────────────────────┘

Day 1: SPRINT 1 SETUP (10-15 minutes)
├─ 00:00  Create GitHub repository
├─ 00:02  Push vulnerable code
├─ 00:05  CodeQL workflow triggers automatically
├─ 00:10  CodeQL scan completes ✅
├─ 00:15  Security alerts appear
└─ 00:20  📸 Capture 5 screenshots

Day 1: SPRINT 2 FIXES (10-15 minutes)
├─ 00:25  Apply security fixes locally
├─ 00:27  Commit and push fixes
├─ 00:30  CodeQL regression test triggers automatically
├─ 00:35  Regression test completes ✅
├─ 00:40  Alerts marked as "Fixed"
└─ 00:45  📸 Capture 5 screenshots

Day 2-3: REPORT WRITING
├─ Review technical documentation
├─ Analyze before/after code
├─ Write vulnerability explanations
├─ Embed screenshots
├─ Explain regression testing
└─ Proofread and submit

Total hands-on time: ~30 minutes
Total project time: 2-3 hours (including report)
```

---

## Screenshot Map

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Screenshot Locations                          │
└─────────────────────────────────────────────────────────────────────┘

GitHub Repository → Actions Tab
   📸 SCREENSHOT #1: Workflow running/completed
   📸 SCREENSHOT #7: Sprint 2 workflow

GitHub Repository → Security Tab → Code scanning
   📸 SCREENSHOT #2: Security alerts overview
   📸 SCREENSHOT #8: Fixed alerts

Security → Click on SQL Injection alert
   📸 SCREENSHOT #3: SQL Injection details

Security → Click on Path Traversal alert
   📸 SCREENSHOT #4: Path Traversal details

Repository → Code Tab → modules/auth.py
   📸 SCREENSHOT #5: Code with annotations

Repository → Commits
   📸 SCREENSHOT #6: Commit history

Security → Compare Sprint 1 vs Sprint 2
   📸 SCREENSHOT #9: Before/after comparison

Repository → .github/workflows/codeql-analysis.yml
   📸 SCREENSHOT #10: Workflow configuration
```

---

## Data Flow Diagrams

```
┌─────────────────────────────────────────────────────────────────────┐
│           SQL Injection Attack Flow (Sprint 1)                       │
└─────────────────────────────────────────────────────────────────────┘

User Browser  →  Flask Route  →  SQL Query  →  Database
    ↓               ↓              ↓             ↓
  Input          Extract         Build        Execute
  ' OR 1=1      username        query        VULNERABLE!
                              (no escape)
                                  ↓
                          ❌ CodeQL detects this flow

┌─────────────────────────────────────────────────────────────────────┐
│           Secure Flow (Sprint 2)                                     │
└─────────────────────────────────────────────────────────────────────┘

User Browser  →  Flask Route  →  SQL Query  →  Database
    ↓               ↓              ↓             ↓
  Input          Extract     Parameterized   Execute
  ' OR 1=1      username        query        SAFE ✅
                              (escaped)
                                  ↓
                          ✅ CodeQL confirms fix
```

---

## Success Indicators

```
✅ SPRINT 1 SUCCESS CRITERIA:
   ✓ Repository created on GitHub
   ✓ Code pushed successfully
   ✓ CodeQL workflow completed (green checkmark)
   ✓ 4-6 HIGH severity alerts visible
   ✓ Alerts show correct files and line numbers
   ✓ 5 screenshots captured

✅ SPRINT 2 SUCCESS CRITERIA:
   ✓ Fixed files applied
   ✓ Sprint 2 commit pushed
   ✓ Regression test workflow completed
   ✓ Previous alerts marked "Fixed"
   ✓ No new HIGH severity alerts
   ✓ 5 additional screenshots captured

✅ ASSIGNMENT COMPLETE:
   ✓ 10 screenshots organized
   ✓ Technical report written
   ✓ Vulnerabilities explained
   ✓ Fixes documented
   ✓ Regression testing demonstrated
   ✓ URLs and commit hashes included
```

---

This visual guide provides a complete picture of the entire project workflow!
