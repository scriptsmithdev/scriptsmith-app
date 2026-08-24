from flask import Flask
import os

app = Flask(__name__)

@app.get("/")
def home():
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Felix Amoah | DevSecOps Platform</title>

    <style>
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #020617, #0f172a, #064e3b);
            color: white;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 30px;
        }}

        .container {{
            width: 100%;
            max-width: 1000px;
            background: rgba(15, 23, 42, 0.94);
            border: 1px solid rgba(94, 234, 212, 0.25);
            border-radius: 22px;
            padding: 45px;
            box-shadow: 0 25px 70px rgba(0, 0, 0, 0.5);
        }}

        .header {{
            text-align: center;
        }}

        .status {{
            display: inline-block;
            background: #16a34a;
            padding: 8px 20px;
            border-radius: 30px;
            font-size: 14px;
            font-weight: bold;
            margin-bottom: 20px;
        }}

        h1 {{
            font-size: 42px;
            margin-bottom: 12px;
        }}

        .subtitle {{
            color: #94a3b8;
            font-size: 18px;
        }}

        .message {{
            text-align: center;
            font-size: 24px;
            color: #5eead4;
            margin: 30px 0;
            font-weight: bold;
        }}

        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 18px;
            margin-top: 25px;
        }}

        .card {{
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 15px;
            padding: 22px;
        }}

        .card h3 {{
            color: #5eead4;
            margin-bottom: 10px;
        }}

        .card p {{
            color: #cbd5e1;
            line-height: 1.6;
        }}

        .technologies {{
            margin-top: 30px;
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            justify-content: center;
        }}

        .tech {{
            background: #1e293b;
            border: 1px solid #334155;
            padding: 9px 15px;
            border-radius: 20px;
            font-size: 14px;
        }}

        .footer {{
            text-align: center;
            margin-top: 35px;
            color: #64748b;
            font-size: 14px;
            line-height: 1.7;
        }}

        @media (max-width: 600px) {{
            .container {{
                padding: 25px;
            }}

            h1 {{
                font-size: 30px;
            }}
        }}
    </style>
</head>

<body>

<div class="container">

    <div class="header">
        <div class="status">● ONLINE</div>

        <h1>Felix Amoah DevSecOps Platform</h1>

        <p class="subtitle">
            Secure Containerized Application
        </p>
    </div>

    <div class="message">
        Secure. Automate. Deploy.
    </div>

    <div class="grid">

        <div class="card">
            <h3>Engineer</h3>
            <p>Felix Amoah</p>
        </div>

        <div class="card">
            <h3>Role</h3>
            <p>DevSecOps Engineer</p>
        </div>

        <div class="card">
            <h3>Environment</h3>
            <p>Docker / Ubuntu</p>
        </div>

        <div class="card">
            <h3>Container</h3>
            <p>{os.uname().nodename}</p>
        </div>

        <div class="card">
            <h3>Deployment</h3>
            <p>Containerized Deployment</p>
        </div>

        <div class="card">
            <h3>Health Check</h3>
            <p>/health</p>
        </div>

    </div>

    <div class="technologies">
        <span class="tech">Linux</span>
        <span class="tech">Git</span>
        <span class="tech">GitHub</span>
        <span class="tech">Docker</span>
        <span class="tech">Terraform</span>
        <span class="tech">AWS</span>
        <span class="tech">CI/CD</span>
    </div>

    <div class="footer">
        Container Scanning • Dependency Scanning • Secret Scanning<br>
        Least Privilege • Signed Commits
    </div>

</div>

</body>
</html>
"""

@app.get("/health")
def health():
    return {"status": "ONLINE"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
