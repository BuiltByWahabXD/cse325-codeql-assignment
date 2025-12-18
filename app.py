"""
Flask Web Application - Main Entry Point
CSE325 Assignment: CodeQL Integration Demo
"""

from flask import Flask
from modules.auth import auth_bp
from modules.dashboard import dashboard_bp

app = Flask(__name__)
app.secret_key = 'dev-secret-key-12345'  # Hardcoded secret for demo

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(dashboard_bp, url_prefix='/dashboard')

@app.route('/')
def index():
    return """
    <h1>Case Management System</h1>
    <p><a href="/auth/login">Login</a></p>
    <p><a href="/dashboard">Dashboard</a></p>
    """

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
