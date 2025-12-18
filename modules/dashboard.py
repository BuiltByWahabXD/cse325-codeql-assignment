"""
Module 2: Case Dashboard & File Handling Module
Sprint 2: SECURE VERSION - Path Traversal vulnerabilities FIXED
"""

from flask import Blueprint, request, jsonify, session, send_file
import sqlite3
import os
from werkzeug.utils import secure_filename

dashboard_bp = Blueprint('dashboard', __name__)

# Define secure base directories
UPLOAD_BASE_DIR = os.path.abspath('uploads')
LOG_BASE_DIR = os.path.abspath('logs')

# Ensure directories exist
os.makedirs(UPLOAD_BASE_DIR, exist_ok=True)
os.makedirs(LOG_BASE_DIR, exist_ok=True)

def is_safe_path(basedir, path):
    """
    SECURITY FIX: Validate that the resolved path is within the base directory
    Prevents path traversal attacks
    """
    # Resolve to absolute path
    requested_path = os.path.abspath(path)
    # Check if it starts with the base directory
    return requested_path.startswith(basedir)

@dashboard_bp.route('/')
def dashboard():
    """
    Display all cases for the logged-in user
    """
    if 'user_id' not in session:
        return jsonify({'status': 'error', 'message': 'Not authenticated'}), 401
    
    conn = sqlite3.connect('cases.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, status FROM cases WHERE created_by = ?", 
                   (session['user_id'],))
    cases = cursor.fetchall()
    conn.close()
    
    html = '<h2>Your Cases</h2><ul>'
    for case in cases:
        html += f'<li><strong>{case[1]}</strong> - {case[3]} (ID: {case[0]})</li>'
    html += '</ul><p><a href="/auth/create-case">Create New Case</a></p>'
    
    return html

@dashboard_bp.route('/upload', methods=['GET', 'POST'])
def upload_file():
    """
    FIXED: Secure file upload with filename validation
    """
    if 'user_id' not in session:
        return jsonify({'status': 'error', 'message': 'Not authenticated'}), 401
    
    if request.method == 'GET':
        return """
        <form method="POST" enctype="multipart/form-data">
            <input name="case_id" placeholder="Case ID" required><br>
            <input type="file" name="file" required><br>
            <button type="submit">Upload</button>
        </form>
        """
    
    case_id = request.form.get('case_id')
    file = request.files.get('file')
    
    if not file:
        return jsonify({'status': 'error', 'message': 'No file provided'}), 400
    
    # SECURE CODE: Use secure_filename to sanitize user input
    safe_filename = secure_filename(file.filename)
    
    if not safe_filename:
        return jsonify({'status': 'error', 'message': 'Invalid filename'}), 400
    
    # Create upload directory within safe base
    upload_dir = os.path.join(UPLOAD_BASE_DIR, f'case_{case_id}')
    os.makedirs(upload_dir, exist_ok=True)
    
    # Save file with validated path
    filepath = os.path.join(upload_dir, safe_filename)
    
    # Additional check: ensure path is within upload directory
    if not is_safe_path(UPLOAD_BASE_DIR, filepath):
        return jsonify({'status': 'error', 'message': 'Invalid upload path'}), 400
    
    file.save(filepath)
    
    return jsonify({
        'status': 'success',
        'message': 'File uploaded successfully',
        'path': os.path.relpath(filepath, UPLOAD_BASE_DIR)
    })

@dashboard_bp.route('/download')
def download_file():
    """
    FIXED: Secure file download with path validation
    Prevents path traversal attacks
    """
    # Get filename from query parameter
    filename = request.args.get('filename')
    
    if not filename:
        return jsonify({'status': 'error', 'message': 'Filename required'}), 400
    
    # SECURE CODE: Validate and sanitize the filename
    safe_filename = secure_filename(filename)
    
    if not safe_filename:
        return jsonify({'status': 'error', 'message': 'Invalid filename'}), 400
    
    # Construct path within safe uploads directory
    filepath = os.path.join(UPLOAD_BASE_DIR, safe_filename)
    
    # SECURITY FIX: Verify the path is within the uploads directory
    if not is_safe_path(UPLOAD_BASE_DIR, filepath):
        return jsonify({'status': 'error', 'message': 'Access denied'}), 403
    
    try:
        return send_file(filepath, as_attachment=True)
    except FileNotFoundError:
        return jsonify({'status': 'error', 'message': 'File not found'}), 404
    except Exception as e:
        return jsonify({'status': 'error', 'message': 'Download error'}), 500

@dashboard_bp.route('/view-log')
def view_log():
    """
    FIXED: Secure log viewing with path validation
    """
    log_file = request.args.get('log', 'app.log')
    
    # SECURE CODE: Sanitize the log filename
    safe_log_file = secure_filename(log_file)
    
    if not safe_log_file:
        return jsonify({'status': 'error', 'message': 'Invalid log file'}), 400
    
    # Construct path within safe logs directory
    log_path = os.path.join(LOG_BASE_DIR, safe_log_file)
    
    # SECURITY FIX: Verify the path is within the logs directory
    if not is_safe_path(LOG_BASE_DIR, log_path):
        return jsonify({'status': 'error', 'message': 'Access denied'}), 403
    
    try:
        with open(log_path, 'r') as f:
            content = f.read()
        return f'<pre>{content}</pre>'
    except FileNotFoundError:
        return jsonify({'status': 'error', 'message': 'Log file not found'}), 404
    except Exception as e:
        return jsonify({'status': 'error', 'message': 'Error reading log'}), 500

@dashboard_bp.route('/export-case')
def export_case():
    """
    Export case data to file (already secure with parameterized queries)
    """
    if 'user_id' not in session:
        return jsonify({'status': 'error', 'message': 'Not authenticated'}), 401
    
    case_id = request.args.get('case_id')
    
    if not case_id:
        return jsonify({'status': 'error', 'message': 'Case ID required'}), 400
    
    conn = sqlite3.connect('cases.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cases WHERE id = ? AND created_by = ?", 
                   (case_id, session['user_id']))
    case = cursor.fetchone()
    conn.close()
    
    if not case:
        return jsonify({'status': 'error', 'message': 'Case not found'}), 404
    
    return jsonify({
        'id': case[0],
        'title': case[1],
        'description': case[2],
        'status': case[3]
    })
