# SPRINT 1: Initial Setup & First CodeQL Scan

## Step 1: Initialize Git Repository

Open PowerShell in your project directory and run:

```powershell
cd "d:\Projects\SCD Project"
git init
git add .
git commit -m "Sprint 1: Initial vulnerable code implementation"
```

## Step 2: Create GitHub Repository

1. Go to https://github.com and log in
2. Click the **"+"** icon (top right) → **"New repository"**
3. Repository name: `cse325-codeql-assignment`
4. Description: `CSE325 Software Construction - CodeQL Integration Demo`
5. Set to **Public** (required for free CodeQL)
6. Do NOT initialize with README (we already have one)
7. Click **"Create repository"**

## Step 3: Push Code to GitHub

Copy the commands from GitHub's "push an existing repository" section:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/cse325-codeql-assignment.git
git branch -M main
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

## Step 4: Enable CodeQL

1. Go to your repository on GitHub
2. Click the **"Settings"** tab
3. In the left sidebar, click **"Code security and analysis"**
4. Scroll to **"Code scanning"** section
5. Click **"Set up"** dropdown next to "CodeQL analysis"
6. Select **"Advanced"**
7. GitHub will show you a workflow file - **SKIP THIS** (we already have one)
8. Go back to your repository main page

## Step 5: Verify CodeQL Workflow is Active

1. Click the **"Actions"** tab in your repository
2. You should see a workflow run named "CodeQL Security Analysis"
3. It will be triggered automatically because you just pushed code
4. Click on the running workflow to watch progress

**⏱️ Wait time**: 2-5 minutes for first scan to complete

## Step 6: View CodeQL Results (Sprint 1)

Once the workflow completes:

1. Click the **"Security"** tab
2. Click **"Code scanning"** in the left sidebar
3. You should see **security alerts** for:
   - **SQL Injection** vulnerabilities (2-3 alerts)
   - **Path Traversal** vulnerabilities (2-3 alerts)

## Step 7: Take Screenshots for Sprint 1

📸 **Screenshot Checklist for Sprint 1:**

1. **Screenshot 1**: Actions tab showing successful CodeQL workflow run
2. **Screenshot 2**: Security → Code scanning page showing ALL alerts
3. **Screenshot 3**: Detailed view of SQL Injection alert in `auth.py`
4. **Screenshot 4**: Detailed view of Path Traversal alert in `dashboard.py`
5. **Screenshot 5**: Code view showing vulnerable code highlighted by CodeQL

---

# SPRINT 2: Apply Fixes & Regression Testing

## Step 8: Apply Security Fixes

Replace vulnerable code with secure versions (files provided separately).

## Step 9: Commit and Push Sprint 2 Changes

```powershell
git add .
git commit -m "Sprint 2: Applied security fixes for SQL injection and path traversal"
git push origin main
```

## Step 10: Watch Automated Regression Testing

1. Go to **"Actions"** tab
2. A new CodeQL workflow will automatically start
3. Wait for it to complete (2-5 minutes)

## Step 11: Verify Vulnerabilities Are Fixed

1. Go to **"Security"** → **"Code scanning"**
2. Previous alerts should show as **"Closed"** or **"Fixed"**
3. No new high-severity alerts should appear

## Step 12: Take Screenshots for Sprint 2

📸 **Screenshot Checklist for Sprint 2:**

6. **Screenshot 6**: GitHub commit showing Sprint 2 fixes
7. **Screenshot 7**: Actions tab showing Sprint 2 CodeQL workflow success
8. **Screenshot 8**: Security alerts page showing alerts marked as "Fixed"
9. **Screenshot 9**: Comparison view (Sprint 1 alerts vs Sprint 2 - no alerts)
10. **Screenshot 10**: CodeQL workflow configuration file (`.github/workflows/codeql-analysis.yml`)

---

## Troubleshooting

### Issue: CodeQL workflow not running
**Solution**: Go to Actions tab → Click "Enable Actions" if needed

### Issue: No alerts appearing
**Solution**: Wait 5-10 minutes. CodeQL processing can take time after workflow completes.

### Issue: Can't push to GitHub
**Solution**: 
```powershell
git config --global user.email "your-email@example.com"
git config --global user.name "Your Name"
```

### Issue: Authentication failed when pushing
**Solution**: Use Personal Access Token instead of password
1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic) with `repo` scope
3. Use token as password when prompted

---

## Understanding Regression Testing

**What happened:**
1. **Sprint 1**: CodeQL scanned vulnerable code → Found 4-6 security issues
2. **Sprint 2**: CodeQL automatically re-scanned after fixes → Verified issues resolved
3. **Regression Testing**: CodeQL ensures:
   - Old vulnerabilities are fixed
   - No new vulnerabilities introduced
   - Code quality maintained across sprints

**This demonstrates AI-driven regression testing because:**
- Automated security analysis (no manual testing needed)
- Continuous integration (runs on every push)
- Pattern recognition (CodeQL uses ML-based queries)
- Tracks issue lifecycle (open → fixed)

---

## Assignment Submission Checklist

✅ **Code Deliverables:**
- [ ] GitHub repository link
- [ ] Sprint 1 commit hash
- [ ] Sprint 2 commit hash

✅ **Screenshots (10 total):**
- [ ] All 10 screenshots as per checklist above

✅ **Documentation:**
- [ ] Explanation of vulnerabilities found
- [ ] Description of fixes applied
- [ ] How CodeQL performed regression testing
- [ ] Benefits of AI-driven testing in CI/CD

✅ **Workflow Evidence:**
- [ ] Link to Actions runs
- [ ] Link to Security alerts page
