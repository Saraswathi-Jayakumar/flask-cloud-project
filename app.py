from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Cloud and DevOps Project</title>
    </head>
    <body>
        <h1>Welcome to Cloud and DevOps!</h1>
        <h2>Flask Application Successfully Deployed</h2>
        <p>Application deployed using:</p>
        <ul>
            <li>Python Flask</li>
            <li>Git and GitHub</li>
            <li>Jenkins CI/CD</li>
            <li>Docker</li>
            <li>AWS EC2</li>
        </ul>
        <p>Congratulations! Your application is running.</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
