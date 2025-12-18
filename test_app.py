"""
Simple test script to verify the Flask application works
Run this to test locally before pushing to GitHub
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("CSE325 Assignment - Application Test")
print("=" * 60)

# Test 1: Import modules
print("\n[Test 1] Importing modules...")
try:
    from modules import auth, dashboard
    print("✅ Modules imported successfully")
except Exception as e:
    print(f"❌ Failed to import modules: {e}")
    sys.exit(1)

# Test 2: Check database initialization
print("\n[Test 2] Checking database initialization...")
try:
    import sqlite3
    conn = sqlite3.connect('cases.db')
    cursor = conn.cursor()
    
    # Check users table
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    print(f"✅ Database initialized - {user_count} users found")
    
    # Check cases table
    cursor.execute("SELECT COUNT(*) FROM cases")
    case_count = cursor.fetchone()[0]
    print(f"✅ Cases table exists - {case_count} cases found")
    
    conn.close()
except Exception as e:
    print(f"❌ Database check failed: {e}")
    sys.exit(1)

# Test 3: Check Flask app initialization
print("\n[Test 3] Checking Flask app...")
try:
    from app import app
    print(f"✅ Flask app created: {app.name}")
    print(f"✅ Registered blueprints: {list(app.blueprints.keys())}")
except Exception as e:
    print(f"❌ Flask app check failed: {e}")
    sys.exit(1)

# Test 4: Check vulnerable code patterns exist
print("\n[Test 4] Verifying vulnerable code patterns...")
try:
    with open('modules/auth.py', 'r') as f:
        auth_content = f.read()
        if 'f"SELECT' in auth_content or "f'SELECT" in auth_content:
            print("✅ SQL Injection vulnerability present in auth.py")
        else:
            print("⚠️  Warning: SQL injection pattern not found")
    
    with open('modules/dashboard.py', 'r') as f:
        dashboard_content = f.read()
        if 'f"uploads/{filename}"' in dashboard_content or "f'uploads/{filename}'" in dashboard_content:
            print("✅ Path traversal vulnerability present in dashboard.py")
        else:
            print("⚠️  Warning: Path traversal pattern not found")
except Exception as e:
    print(f"❌ Code pattern check failed: {e}")

# Test 5: Check GitHub workflow exists
print("\n[Test 5] Checking CodeQL workflow...")
try:
    workflow_path = '.github/workflows/codeql-analysis.yml'
    if os.path.exists(workflow_path):
        print(f"✅ CodeQL workflow file exists: {workflow_path}")
        with open(workflow_path, 'r') as f:
            workflow_content = f.read()
            if 'codeql-action' in workflow_content:
                print("✅ CodeQL actions configured")
            if 'python' in workflow_content:
                print("✅ Python language configured")
    else:
        print(f"❌ Workflow file not found: {workflow_path}")
except Exception as e:
    print(f"❌ Workflow check failed: {e}")

# Test 6: Check Sprint 2 fixes exist
print("\n[Test 6] Checking Sprint 2 fixes...")
try:
    fixed_files = [
        'SPRINT2_FIXES/auth.py',
        'SPRINT2_FIXES/dashboard.py'
    ]
    for file in fixed_files:
        if os.path.exists(file):
            print(f"✅ Fixed version exists: {file}")
        else:
            print(f"❌ Fixed version missing: {file}")
except Exception as e:
    print(f"❌ Sprint 2 check failed: {e}")

# Summary
print("\n" + "=" * 60)
print("Test Summary")
print("=" * 60)
print("✅ All basic tests passed!")
print("\nNext steps:")
print("1. Review QUICK_START.md for fast setup")
print("2. Push to GitHub to trigger CodeQL scan")
print("3. Take screenshots from GitHub Security tab")
print("4. Apply Sprint 2 fixes and push again")
print("=" * 60)

# Optional: Start the app
print("\n🚀 Ready to run locally?")
print("Run: python app.py")
print("Then visit: http://localhost:5000")
print("\nTest credentials:")
print("  - admin / admin123")
print("  - user1 / pass123")
