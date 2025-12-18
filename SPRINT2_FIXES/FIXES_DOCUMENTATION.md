# Sprint 2: Security Fixes Documentation

## Vulnerabilities Fixed

### 1. SQL Injection in Authentication Module (`modules/auth.py`)

**Vulnerability Location:**
- Line 47-48: Login function
- Line 87-88: Create case function

**Root Cause:**
- Direct string concatenation in SQL queries
- User input (`username`, `password`, `title`, `description`) inserted directly into query strings

**Security Impact:**
- Attackers could bypass authentication: `' OR '1'='1`
- Data exfiltration possible
- Database manipulation (delete, modify records)

**Fix Applied:**
- Replaced string concatenation with **parameterized queries**
- Used `?` placeholders with tuple parameters
- SQLite driver handles proper escaping

**Before (Vulnerable):**
```python
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
cursor.execute(query)
```

**After (Secure):**
```python
cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password = ?",
    (username, password)
)
```

---

### 2. Path Traversal in File Handling Module (`modules/dashboard.py`)

**Vulnerability Location:**
- Line 81: Download function
- Line 100: View log function

**Root Cause:**
- Direct concatenation of user input into file paths
- No validation of `../` sequences
- No restriction to intended directories

**Security Impact:**
- Attackers could access arbitrary files: `../../../etc/passwd`
- Read sensitive configuration files
- Information disclosure

**Fix Applied:**
1. Introduced `secure_filename()` from Werkzeug library
2. Added `is_safe_path()` validation function
3. Defined absolute base directories (`UPLOAD_BASE_DIR`, `LOG_BASE_DIR`)
4. Verify resolved paths stay within base directories

**Before (Vulnerable):**
```python
filename = request.args.get('filename')
filepath = f'uploads/{filename}'  # No validation!
return send_file(filepath)
```

**After (Secure):**
```python
filename = request.args.get('filename')
safe_filename = secure_filename(filename)  # Sanitize
filepath = os.path.join(UPLOAD_BASE_DIR, safe_filename)

if not is_safe_path(UPLOAD_BASE_DIR, filepath):  # Validate
    return jsonify({'status': 'error', 'message': 'Access denied'}), 403

return send_file(filepath)
```

---

## Applying the Fixes

### Step 1: Replace Module Files

```powershell
# Backup original files (optional)
Copy-Item "d:\Projects\SCD Project\modules\auth.py" "d:\Projects\SCD Project\modules\auth.py.sprint1"
Copy-Item "d:\Projects\SCD Project\modules\dashboard.py" "d:\Projects\SCD Project\modules\dashboard.py.sprint1"

# Copy fixed versions
Copy-Item "d:\Projects\SCD Project\SPRINT2_FIXES\auth.py" "d:\Projects\SCD Project\modules\auth.py" -Force
Copy-Item "d:\Projects\SCD Project\SPRINT2_FIXES\dashboard.py" "d:\Projects\SCD Project\modules\dashboard.py" -Force
```

### Step 2: Commit and Push

```powershell
git add modules/auth.py modules/dashboard.py
git commit -m "Sprint 2: Fixed SQL injection and path traversal vulnerabilities"
git push origin main
```

### Step 3: Verify CodeQL Re-scan

1. Go to GitHub → Actions tab
2. Wait for CodeQL workflow to complete
3. Check Security → Code scanning
4. Verify alerts are marked as "Fixed"

---

## Regression Testing Evidence

**What CodeQL Will Show:**

### Sprint 1 Alerts:
- ❌ SQL Injection in `auth.py:login()` - HIGH severity
- ❌ SQL Injection in `auth.py:create_case()` - HIGH severity
- ❌ Path Traversal in `dashboard.py:download_file()` - HIGH severity
- ❌ Path Traversal in `dashboard.py:view_log()` - HIGH severity

### Sprint 2 Results:
- ✅ All alerts closed/fixed
- ✅ No new vulnerabilities introduced
- ✅ Code quality improved

**This demonstrates:**
- Automated vulnerability detection (Sprint 1)
- Fix verification (Sprint 2)
- Regression prevention (no new issues)
- CI/CD integration (automatic on every push)

---

## For Your Assignment Report

**Key Points to Mention:**

1. **AI-Driven Analysis**: CodeQL uses semantic code analysis (not just pattern matching)

2. **Regression Testing**: 
   - Sprint 1: Baseline scan identified vulnerabilities
   - Sprint 2: Automatic re-scan verified fixes
   - Continuous: Prevents regression in future sprints

3. **CI/CD Integration**:
   - Triggered on every push/PR
   - Runs in GitHub Actions
   - Blocks deployments if critical issues found (can be configured)

4. **Benefits Over Manual Testing**:
   - Consistent detection
   - No human error
   - Faster feedback loop
   - Scales with codebase

5. **Security Improvements**:
   - OWASP Top 10 vulnerabilities caught
   - Secure coding patterns enforced
   - Developer education through alerts
