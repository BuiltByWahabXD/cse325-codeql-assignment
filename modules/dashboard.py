"""
Module 2: Case Dashboard & File Handling Module
Sprint 1: Contains Path Traversal vulnerability (intentional)
"""

from flask import Blueprint, request, jsonify, session, send_file
import sqlite3
import os

dashboard_bp = Blueprint('dashboard', __name__)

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
    File upload endpoint for case documents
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
    
    # Create upload directory
    upload_dir = f'uploads/case_{case_id}'
    os.makedirs(upload_dir, exist_ok=True)
    
    # Save file
    filepath = os.path.join(upload_dir, file.filename)
    file.save(filepath)
    
    return jsonify({
        'status': 'success',
        'message': 'File uploaded successfully',
        'path': filepath
    })

@dashboard_bp.route('/download')
def download_file():
    """
    VULNERABILITY: Path Traversal / Uncontrolled file path
    This endpoint allows arbitrary file access through path traversal
    """
    # Get filename from query parameter
    filename = request.args.get('filename')
    
    if not filename:
        return jsonify({'status': 'error', 'message': 'Filename required'}), 400
    
    # VULNERABLE CODE: No path validation
    # Attacker can use ../../../etc/passwd or similar
    filepath = f'uploads/{filename}'
    
    try:
        # This will serve ANY file the attacker specifies
        return send_file(filepath, as_attachment=True)
    except FileNotFoundError:
        return jsonify({'status': 'error', 'message': 'File not found'}), 404
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@dashboard_bp.route('/view-log')
def view_log():
    """
    VULNERABILITY: Additional path traversal example
    View application logs - vulnerable to directory traversal
    """
    log_file = request.args.get('log', 'app.log')
    
    # VULNERABLE CODE: Direct file path construction
    log_path = f'logs/{log_file}'
    
    try:
        with open(log_path, 'r') as f:
            content = f.read()
        return f'<pre>{content}</pre>'
    except FileNotFoundError:
        return jsonify({'status': 'error', 'message': 'Log file not found'}), 404
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@dashboard_bp.route('/export-case')
def export_case():
    """
    Export case data to file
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
