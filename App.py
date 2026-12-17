
import os
from flask import Flask, render_template_string
import mysql.connector

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret")


    def get_db():
    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        ssl_ca="isrgrootx1.pem",
        ssl_verify_cert=True
    )

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
        <title>UniAttend</title>
        <style>
            body {
                background: #101827;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 40px 15px;
            }
            .box {
                background: #1e293b;
                padding: 30px;
                border-radius: 18px;
                max-width: 450px;
                margin: auto;
            }
            h1 { color: #38bdf8; }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>UniAttend</h1>
            <h2>نظام إدارة الحضور الجامعي</h2>
            <p>مرحباً بك في منصة UniAttend</p>
            <p>النظام قيد الإعداد والتطوير</p>
        </div>
    </body>
    </html>
    """)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 5000)))
