# Step-by-Step GitHub Actions Guide

## 🎯 This guide provides the EXACT actions to perform on GitHub

---

## PHASE 1: Initial Repository Setup

### Action 1: Create New Repository

1. Navigate to: https://github.com
2. Click the **"+"** icon (top-right corner)
3. Select **"New repository"**

**Settings:**
- Repository name: `cse325-codeql-assignment`
- Description: `CSE325 Software Construction - CodeQL Regression Testing Demo`
- Visibility: **Public** (required for free CodeQL)
- ❌ **DO NOT** check "Initialize with README"
- ❌ **DO NOT** add .gitignore
- ❌ **DO NOT** choose a license
- Click **"Create repository"**

📸 **Screenshot Opportunity**: Repository creation page

---

### Action 2: Push Local Code to GitHub

**Open PowerShell** in `d:\Projects\SCD Project`:

```powershell
# Initialize Git repository
git init

# Add all files
git add .

# Create Sprint 1 commit
git commit -m "Sprint 1: Initial vulnerable code implementation"

# Connect to GitHub (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/cse325-codeql-assignment.git

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

**If authentication fails:**
```powershell
# You'll need a Personal Access Token (PAT)
# Go to: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
# Click "Generate new token (classic)"
# Select scopes: repo (all), workflow
# Copy the token
# Use it as password when prompted by Git
```

---

## PHASE 2: Enable and Verify CodeQL

### Action 3: Verify Actions Workflow Started

1. Go to your repository: `https://github.com/YOUR_USERNAME/cse325-codeql-assignment`
2. Click the **"Actions"** tab
3. You should see a workflow run named **"CodeQL Security Analysis"**
4. Status should be 🟡 "In progress" or ✅ "Completed"

**What's happening:**
- GitHub detected `.github/workflows/codeql-analysis.yml`
- Automatically started the workflow
- Running CodeQL security analysis

⏱️ **Wait Time**: 2-5 minutes for first scan

📸 **Screenshot #1**: Actions tab showing workflow running or completed

---

### Action 4: Monitor Workflow Progress (Optional)

**To watch live:**
1. Click on the workflow run name
2. Click on the job: **"Analyze Python Code"**
3. Watch steps execute:
   - ✅ Checkout repository
   - ✅ Initialize CodeQL
   - ✅ Autobuild
   - ✅ Perform CodeQL Analysis

📸 **Screenshot Bonus**: Detailed workflow execution view

---

### Action 5: View Security Alerts

**Once workflow completes:**

1. Click the **"Security"** tab
2. In left sidebar, click **"Code scanning"**
3. You should see **4-6 alerts** (HIGH severity)

**Expected Alerts:**
- "SQL query built from user-controlled sources" (2 instances)
- "Uncontrolled data used in path expression" (2-3 instances)

📸 **Screenshot #2**: Security alerts overview page

---

### Action 6: Examine SQL Injection Alert

1. Click on any alert titled: **"SQL query built from user-controlled sources"**
2. Review the details page showing:
   - **Severity**: High
   - **File**: `modules/auth.py`
   - **Lines**: ~47-52 or ~87-92
   - **Description**: Explains the vulnerability
   - **Recommendation**: Use parameterized queries
   - **Data flow** (if shown): Traces user input to SQL execution

📸 **Screenshot #3**: SQL Injection alert detail view

---

### Action 7: Examine Path Traversal Alert

1. Go back to Code scanning alerts
2. Click on alert: **"Uncontrolled data used in path expression"**
3. Review details:
   - **Severity**: High
   - **File**: `modules/dashboard.py`
   - **Lines**: ~81-85 or ~100-105
   - **Description**: Explains path traversal risk
   - **Recommendation**: Validate and sanitize file paths

📸 **Screenshot #4**: Path Traversal alert detail view

---

### Action 8: View Code with Annotations

1. Click the **"Code"** tab
2. Navigate to: `modules/auth.py`
3. You may see security alert icons on vulnerable lines (depends on GitHub UI)
4. Alternatively, click **"View file"** from an alert page

📸 **Screenshot #5**: Code view (with or without annotations)

---

## PHASE 3: Apply Security Fixes (Sprint 2)

### Action 9: Copy Fixed Files Locally

**In PowerShell:**

```powershell
cd "d:\Projects\SCD Project"

# Backup originals (optional)
Copy-Item "modules\auth.py" "modules\auth.py.backup"
Copy-Item "modules\dashboard.py" "modules\dashboard.py.backup"

# Copy fixed versions
Copy-Item "SPRINT2_FIXES\auth.py" "modules\auth.py" -Force
Copy-Item "SPRINT2_FIXES\dashboard.py" "modules\dashboard.py" -Force
```

---

### Action 10: Commit and Push Sprint 2 Changes

```powershell
# Stage changed files
git add modules/auth.py modules/dashboard.py

# Create Sprint 2 commit
git commit -m "Sprint 2: Fixed SQL injection and path traversal vulnerabilities"

# Push to GitHub
git push origin main
```

📸 **Screenshot #6**: PowerShell showing commit and push commands

---

### Action 11: Verify Sprint 2 Workflow Triggered

1. Go to **Actions** tab immediately after pushing
2. A new workflow run should appear automatically
3. Name: **"CodeQL Security Analysis"**
4. Triggered by: **push** (your Sprint 2 commit)

⏱️ **Wait**: 2-5 minutes for workflow to complete

📸 **Screenshot #7**: Actions tab showing Sprint 2 workflow

---

### Action 12: View Commit History

1. Click the **"Code"** tab
2. Click on **"X commits"** (top-left, under repo name)
3. You should see:
   - **Latest**: "Sprint 2: Fixed SQL injection and path traversal..."
   - **Previous**: "Sprint 1: Initial vulnerable code implementation"

📸 **Screenshot #6 (alternative)**: Commit history view

---

## PHASE 4: Verify Fixes and Regression Testing

### Action 13: Check Security Alerts Status

1. Go to **Security** → **Code scanning**
2. Alerts should now show as:
   - **"Closed as fixed in #COMMIT_HASH"**
   - Or moved to "Closed" filter

**To see closed alerts:**
- Click filter dropdown (near "Open")
- Select **"Closed"**
- View all previously open alerts now marked as fixed

📸 **Screenshot #8**: Security page showing alerts marked as fixed

---

### Action 14: Compare Sprint 1 vs Sprint 2 Results

**Option A - Single View:**
1. Security → Code scanning
2. Use filters to toggle between "Open" and "Closed"
3. Notice Sprint 1 had 4-6 alerts, Sprint 2 has 0 open

**Option B - Side-by-Side (for report):**
- Take two separate screenshots
- Left: Sprint 1 state (4-6 open alerts) - may need to look at older views
- Right: Sprint 2 state (0 open alerts)

📸 **Screenshot #9**: Before/after comparison

---

### Action 15: View Workflow Configuration

1. Click **"Code"** tab
2. Navigate to: `.github/workflows/codeql-analysis.yml`
3. View the complete YAML configuration

**Key sections to highlight:**
- **Triggers**: `on: push, pull_request, schedule`
- **Language**: `python`
- **Queries**: `security-extended, security-and-quality`
- **Steps**: init, autobuild, analyze

📸 **Screenshot #10**: Workflow YAML file

---

## PHASE 5: Additional Evidence (Optional)

### Action 16: View Alert Timeline (Bonus)

1. Open any closed alert
2. Look for timeline showing:
   - "Opened" date (Sprint 1)
   - "Fixed" date (Sprint 2)
   - Commit that fixed it

📸 **Screenshot Bonus**: Alert lifecycle timeline

---

### Action 17: View CodeQL Query Details (Bonus)

1. Open any alert detail page
2. Click **"Show more"** or **"View query"**
3. See:
   - Query ID (e.g., `py/sql-injection`)
   - CWE reference (e.g., CWE-89)
   - Query source code (optional)

📸 **Screenshot Bonus**: Query details and CWE mapping

---

### Action 18: Check Workflow Runs Summary (Bonus)

1. Go to **Actions** tab
2. View the list of all workflow runs
3. Should show:
   - Sprint 2 run (recent) - ✅ Success
   - Sprint 1 run (earlier) - ✅ Success
   - Different commit SHAs

📸 **Screenshot Bonus**: Workflow runs history

---

## PHASE 6: Repository Settings Review

### Action 19: Verify Code Security Settings

1. Click **"Settings"** tab
2. In left sidebar, click **"Code security and analysis"**
3. Verify:
   - ✅ **Dependency graph**: Enabled
   - ✅ **Dependabot alerts**: Enabled (optional)
   - ✅ **Code scanning**: Active (shows "CodeQL")

📸 **Screenshot Bonus**: Security settings page

---

## PHASE 7: Final Checks

### Action 20: Create URLs List for Submission

**Collect these URLs:**

1. **Repository URL**:
   ```
   https://github.com/YOUR_USERNAME/cse325-codeql-assignment
   ```

2. **Actions URL**:
   ```
   https://github.com/YOUR_USERNAME/cse325-codeql-assignment/actions
   ```

3. **Security Alerts URL**:
   ```
   https://github.com/YOUR_USERNAME/cse325-codeql-assignment/security/code-scanning
   ```

4. **Sprint 1 Commit URL**:
   ```
   https://github.com/YOUR_USERNAME/cse325-codeql-assignment/commit/SPRINT1_COMMIT_HASH
   ```

5. **Sprint 2 Commit URL**:
   ```
   https://github.com/YOUR_USERNAME/cse325-codeql-assignment/commit/SPRINT2_COMMIT_HASH
   ```

**To get commit hashes:**
```powershell
git log --oneline
```

---

## Troubleshooting Common Issues

### Issue: "Workflow not running"

**Solution:**
1. Go to **Actions** tab
2. If you see "Workflows disabled" banner:
   - Click **"I understand my workflows, go ahead and enable them"**
3. Or go to: Settings → Actions → General
4. Enable: **"Allow all actions and reusable workflows"**
5. Manually trigger: Actions → CodeQL → Run workflow

---

### Issue: "No security alerts appearing"

**Checklist:**
- ✅ Workflow completed successfully (green checkmark)
- ✅ Waited 10-15 minutes (CodeQL processing delay)
- ✅ Repository is public
- ✅ Python files are in the correct structure

**Force re-scan:**
1. Make a small change (add comment to any file)
2. Commit and push
3. Wait for new workflow run

---

### Issue: "Alerts not closing after Sprint 2"

**Verify:**
- Fixed files actually copied? Check: `git diff`
- Pushed to same branch (main)?
- Workflow completed successfully?

**Manual close (if needed):**
1. Open alert
2. Click **"Dismiss alert"** (if available)
3. Select reason: "Used in tests" or "False positive"
4. Note: Explain in report why you manually closed

---

### Issue: "Authentication failed when pushing"

**Solution - Use Personal Access Token:**

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token (classic)"**
3. Token name: `CSE325 Assignment`
4. Expiration: 30 days
5. Scopes: Check ✅ **repo** (all sub-options)
6. Click **"Generate token"**
7. **Copy token** (you won't see it again!)
8. When Git prompts for password, paste the token

**Save token for future use:**
```powershell
# Windows Credential Manager will remember it
git config --global credential.helper wincred
```

---

## Quick Reference: PowerShell Commands

```powershell
# Navigate to project
cd "d:\Projects\SCD Project"

# Check Git status
git status

# View commit history
git log --oneline

# View differences
git diff

# Stage specific files
git add modules/auth.py modules/dashboard.py

# Commit with message
git commit -m "Your message here"

# Push to GitHub
git push origin main

# View remote URL
git remote -v

# Test app locally (optional)
python test_app.py
python app.py
```

---

## Checklist: Actions Completed

**Sprint 1:**
- [ ] Repository created on GitHub
- [ ] Local code pushed to repository
- [ ] CodeQL workflow automatically triggered
- [ ] Workflow completed successfully
- [ ] Security alerts visible (4-6 HIGH severity)
- [ ] Screenshots 1-5 captured

**Sprint 2:**
- [ ] Fixed files copied to modules/
- [ ] Changes committed and pushed
- [ ] Sprint 2 workflow triggered automatically
- [ ] Workflow completed successfully
- [ ] Alerts marked as "Fixed"
- [ ] Screenshots 6-10 captured

**Documentation:**
- [ ] Repository URLs collected
- [ ] Commit hashes noted
- [ ] All screenshots organized
- [ ] Ready for report writing

---

## 🎉 Congratulations!

You've successfully:
✅ Created a Flask web application with security vulnerabilities
✅ Integrated GitHub CodeQL for automated security scanning
✅ Demonstrated two development sprints
✅ Performed automated regression testing
✅ Collected evidence for assignment submission

**Next Step**: Write your report using the screenshots and evidence collected!
