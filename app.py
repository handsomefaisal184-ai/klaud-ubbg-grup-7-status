import os
from flask import Flask, render_template

app = Flask(__name__)

@app.get("/")
def home():
    return render_template(
        "index.html",
        app_name=os.getenv("APP_NAME", "Kelompok 7 - CI/CD Pipeline"),
        commit_sha=os.getenv("COMMIT_SHA", "local-development"),
        environment=os.getenv("ENVIRONMENT", "development"),
    )

@app.get("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
