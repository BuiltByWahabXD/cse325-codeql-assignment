"""
Module 1: Authentication & Case Creation Module
Sprint 2: SECURE VERSION - SQL Injection vulnerabilities FIXED
"""

from flask import Blueprint, request, jsonify, session
import sqlite3

auth_bp = Blueprint('auth', __name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('cases.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'open',
            created_by INTEGER,
            FOREIGN KEY (created_by) REFERENCES users(id)
        )
    ''')
    # Insert test user
    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")
        cursor.execute("INSERT INTO users (username, password, role) VALUES ('user1', 'pass123', 'user')")
    except sqlite3.IntegrityError:
        pass
    conn.commit()
    conn.close()

init_db()

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """
    FIXED: Using parameterized queries to prevent SQL injection
    """
    if request.method == 'GET':
        return """
        <form method="POST">
            <input name="username" placeholder="Username" required><br>
            <input name="password" type="password" placeholder="Password" required><br>
            <button type="submit">Login</button>
        </form>
        """
    
    username = request.form.get('username')
    password = request.form.get('password')
    
    # SECURE CODE: Using parameterized queries with placeholders
    conn = sqlite3.connect('cases.db')
    cursor = conn.cursor()
    
    try:
        # Fixed: Using ? placeholders prevents SQL injection
        cursor.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        )
        user = cursor.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['role'] = user[3]
            return jsonify({
                'status': 'success',
                'message': f'Welcome {user[1]}!',
                'redirect': '/dashboard'
            })
        else:
            return jsonify({'status': 'error', 'message': 'Invalid credentials'}), 401
    except Exception as e:
        conn.close()
        return jsonify({'status': 'error', 'message': 'Authentication error'}), 500

@auth_bp.route('/create-case', methods=['GET', 'POST'])
def create_case():
    """
    FIXED: Using parameterized queries for case creation
    """
    if 'user_id' not in session:
        return jsonify({'status': 'error', 'message': 'Not authenticated'}), 401
    
    if request.method == 'GET':
        return """
        <form method="POST">
            <input name="title" placeholder="Case Title" required><br>
            <textarea name="description" placeholder="Description"></textarea><br>
            <button type="submit">Create Case</button>
        </form>
        """
    
    title = request.form.get('title')
    description = request.form.get('description')
    user_id = session.get('user_id')
    
    # SECURE CODE: Using parameterized INSERT statement
    conn = sqlite3.connect('cases.db')
    cursor = conn.cursor()
    
    try:
        # Fixed: Using ? placeholders prevents SQL injection
        cursor.execute(
            "INSERT INTO cases (title, description, created_by) VALUES (?, ?, ?)",
            (title, description, user_id)
        )
        conn.commit()
        case_id = cursor.lastrowid
        conn.close()
        return jsonify({
            'status': 'success',
            'message': 'Case created successfully',
            'case_id': case_id
        })
    except Exception as e:
        conn.close()
        return jsonify({'status': 'error', 'message': 'Failed to create case'}), 500

@auth_bp.route('/logout')
def logout():
    session.clear()
    return jsonify({'status': 'success', 'message': 'Logged out successfully'})
