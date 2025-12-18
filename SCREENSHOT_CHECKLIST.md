# 📸 Screenshot Checklist for CSE325 Assignment

## Sprint 1: Initial Vulnerable Code Scan

### Screenshot 1: GitHub Actions - CodeQL Workflow Running
**Location**: Repository → Actions tab
**Capture**: 
- Workflow name: "CodeQL Security Analysis"
- Status: ✅ Completed successfully
- Triggered by: Push to main branch
- Duration and timestamp

**Why Important**: Shows CI/CD integration and automated execution

---

### Screenshot 2: Security Alerts Overview
**Location**: Repository → Security tab → Code scanning alerts
**Capture**:
- List view of all detected vulnerabilities
- Show 4-6 alerts (SQL Injection + Path Traversal)
- Alert severity levels (HIGH)
- Affected files visible

**Why Important**: Demonstrates CodeQL's detection capability

---

### Screenshot 3: SQL Injection Alert - Detailed View
**Location**: Click on any SQL Injection alert from the list
**Capture**:
- Alert title: "SQL query built from user-controlled sources"
- Severity: HIGH
- File: `modules/auth.py`
- Code snippet with vulnerability highlighted
- Data flow visualization (if available)
- Description and recommendation

**Why Important**: Shows specific vulnerability details for Module 1

---

### Screenshot 4: Path Traversal Alert - Detailed View
**Location**: Click on path traversal alert
**Capture**:
- Alert title: "Uncontrolled data used in path expression"
- Severity: HIGH
- File: `modules/dashboard.py`
- Vulnerable code section highlighted
- Explanation of the security risk

**Why Important**: Shows specific vulnerability details for Module 2

---

### Screenshot 5: Code View with CodeQL Annotations
**Location**: Repository → Code tab → Open `modules/auth.py`
**Capture**:
- Source code view
- Security alert icons/annotations on vulnerable lines
- Hover tooltip showing alert summary (if visible)

**Why Important**: Shows integration of security analysis in code review

---

## Sprint 2: Security Fixes & Regression Testing

### Screenshot 6: Git Commit History
**Location**: Repository → Commits (or use `git log --oneline`)
**Capture**:
- Sprint 1 commit: "Sprint 1: Initial vulnerable code implementation"
- Sprint 2 commit: "Sprint 2: Fixed SQL injection and path traversal vulnerabilities"
- Commit hashes and timestamps

**Why Important**: Shows development progression across sprints

---

### Screenshot 7: Sprint 2 CodeQL Workflow Success
**Location**: Actions tab → Latest workflow run
**Capture**:
- Workflow triggered by Sprint 2 push
- Status: ✅ Success
- "Perform CodeQL Analysis" step completed
- Show it ran after fixes were committed

**Why Important**: Demonstrates automated regression testing

---

### Screenshot 8: Closed/Fixed Alerts
**Location**: Security → Code scanning alerts
**Capture**:
- Filter showing "Closed" alerts
- Previous HIGH severity alerts now marked as "Fixed"
- "Fixed in #commit_hash" notation
- Status change from Open → Closed

**Why Important**: Proves vulnerabilities were remediated

---

### Screenshot 9: Alert Comparison View
**Location**: Security tab or create a side-by-side comparison
**Capture**:
**Option A**: Single screenshot showing:
- Alerts tab with filter "Closed as fixed"
- List showing Sprint 1 dates vs Sprint 2 fix dates

**Option B**: Two screenshots side-by-side:
- Left: Sprint 1 (4-6 open alerts)
- Right: Sprint 2 (0 open alerts, all fixed)

**Why Important**: Visual proof of regression testing success

---

### Screenshot 10: CodeQL Workflow Configuration
**Location**: Repository → `.github/workflows/codeql-analysis.yml`
**Capture**:
- Complete workflow YAML file
- Highlight key sections:
  - Triggers (push, pull_request, schedule)
  - Language: python
  - Queries: security-extended
  - Steps: init, autobuild, analyze

**Why Important**: Shows technical implementation of CI/CD security testing

---

## Bonus Screenshots (Optional but Impressive)

### Screenshot 11: CodeQL Query Details
**Location**: Click "Show more" on any alert → View query
**Capture**:
- Query ID (e.g., `py/sql-injection`)
- Query description
- CWE reference (CWE-89, CWE-22)
- Severity justification

---

### Screenshot 12: Pull Request Integration (Advanced)
**If you create a PR**:
**Location**: Create a branch, make a change, open PR
**Capture**:
- PR showing CodeQL check status
- "CodeQL / Analyze (python)" check passing
- Comment from CodeQL bot (if any)

---

### Screenshot 13: Security Overview Dashboard
**Location**: Security tab → Overview
**Capture**:
- Security advisories section
- Dependency graph
- Code scanning summary
- Secret scanning status

---

## Screenshot Organization for Submission

### Recommended Structure:

```
CSE325_Assignment_Screenshots/
├── Sprint1_Initial_Scan/
│   ├── 01_Actions_Workflow_Running.png
│   ├── 02_Security_Alerts_Overview.png
│   ├── 03_SQL_Injection_Detail.png
│   ├── 04_Path_Traversal_Detail.png
│   └── 05_Code_Annotations.png
│
├── Sprint2_Fixes_Regression/
│   ├── 06_Commit_History.png
│   ├── 07_Sprint2_Workflow_Success.png
│   ├── 08_Fixed_Alerts.png
│   ├── 09_Alert_Comparison.png
│   └── 10_Workflow_Configuration.png
│
└── Bonus_Advanced/
    ├── 11_Query_Details.png
    ├── 12_PR_Integration.png
    └── 13_Security_Dashboard.png
```

---

## Tips for High-Quality Screenshots

✅ **DO:**
- Use full browser window (maximize)
- Ensure text is readable (zoom if needed)
- Capture URL bar to show you're on GitHub
- Include timestamps/dates
- Use consistent browser theme
- Crop out unnecessary tabs/bookmarks
- Add annotations/arrows in your report (not on screenshots)

❌ **DON'T:**
- Take photos of screen with phone
- Include sensitive personal information
- Use blurry or low-resolution images
- Crop out important context (repo name, dates)
- Mix screenshots from different repositories

---

## Screenshot Capture Tools

**Windows:**
- `Win + Shift + S` - Snipping Tool (recommended)
- `Win + PrtScn` - Full screenshot
- **Greenshot** or **ShareX** (free tools)

**Browser Extensions:**
- Awesome Screenshot
- FireShot

---

## Verification Checklist Before Submission

- [ ] All 10 required screenshots captured
- [ ] Screenshots show YOUR repository name
- [ ] Dates/times are visible and consistent
- [ ] Vulnerability details are clearly readable
- [ ] Both Sprint 1 and Sprint 2 evidence included
- [ ] File names are descriptive and numbered
- [ ] All images are in PNG or JPEG format
- [ ] Total file size is reasonable for submission

---

## Using Screenshots in Your Report

### Suggested Report Structure:

**Section 1: Introduction**
- Project overview
- Modules description

**Section 2: Sprint 1 - Vulnerability Detection**
- Screenshot 1, 2, 3, 4, 5
- Explain what CodeQL found

**Section 3: Security Analysis**
- Discuss vulnerabilities
- Reference screenshots 3 & 4

**Section 4: Sprint 2 - Remediation**
- Code fixes explanation
- Screenshot 6, 7, 8, 9

**Section 5: Regression Testing**
- How CodeQL verified fixes
- Screenshot 9, 10

**Section 6: CI/CD Integration**
- Workflow explanation
- Screenshot 10

**Section 7: Conclusion**
- Benefits of AI-driven testing
- Lessons learned

---

## Expected Results Summary

| Metric | Sprint 1 | Sprint 2 |
|--------|----------|----------|
| CodeQL Scans | 1 | 2 (cumulative) |
| High Severity Alerts | 4-6 | 0 |
| Medium Severity Alerts | 0-2 | 0 |
| Fixed Vulnerabilities | - | 4-6 |
| New Issues Introduced | - | 0 |
| Regression Tests Passed | - | ✅ |

This demonstrates successful AI-driven regression testing across two development sprints!
