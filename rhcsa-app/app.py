import os
import socket
from flask import Flask, send_from_directory, render_template_string

app = Flask(__name__)

# Color map for the header based on hostname
COLOR_MAP = {
    "rk1": "#0d1f33", "rk2": "#2d0f0d", "rk3": "#0f2d1a", "rk4": "#ffffff",
}

# Updated Index Template with 4 Links
INDEX_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Exam Prep Portal</title>
    <style>
        body { font-family: sans-serif; background: #0d1117; color: #e6edf3; padding: 40px; text-align: center; }
        .card { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px; margin: 10px auto; width: 350px; }
        a { color: #58a6ff; text-decoration: none; font-size: 1.2rem; display: block; }
        a:hover { text-decoration: underline; }
        h1 { color: #ff4444; }
    </style>
</head>
<body>
    <h1>Study Guide Portal</h1>
    <div class="card"><a href="/cheat-sheet">01. RHCSA Command Cheat Sheet</a></div>
    <div class="card"><a href="/rhcsa-exam">02. RHCSA Practice Exam (RHEL 10)</a></div>
    <div class="card"><a href="/multi-server-labs">03. RHCSA Multi-Server Labs</a></div>
    <div class="card"><a href="/debian-exam">04. Debian Sysadmin Practice Exam</a></div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(INDEX_TEMPLATE)

@app.route('/cheat-sheet')
def cheat_sheet():
    return send_from_directory('.', 'RHCSA-EX200-CheatSheet.html')

@app.route('/rhcsa-exam')
def rhcsa_exam():
    return send_from_directory('.', 'RHCSA_RHEL10_Practice_Exam.html')

@app.route('/multi-server-labs')
def multi_labs():
    # Serves the multi-server scenario file
    return send_from_directory('.', 'RHCSA_EX200_Multi-Server_Labs.html')

@app.route('/debian-exam')
def debian_exam():
    return send_from_directory('.', 'Debian_Sysadmin_Practice_Exam.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)