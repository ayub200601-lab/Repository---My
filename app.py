
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def beranda():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">
        <title>Website Saya</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f1f5f9;
                margin: 0;
                color: #1e293b;
            }
            header {
                background: #0f766e;
                color: white;
                text-align: center;
                padding: 30px;
            }
            main {
                max-width: 800px;
                margin: 30px auto;
                padding: 25px;
                background: white;
                border-radius: 12px;
            }
            a {
                display: inline-block;
                background: #0f766e;
                color: white;
                padding: 12px;
                margin: 5px;
                text-decoration: none;
                border-radius: 6px;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>Selamat Datang</h1>
            <p>Website Resmi Saya</p>
        </header>
        <main>
            <h2>Halo, Pengunjung!</h2>
            <p>Website ini dibangun menggunakan Python Flask.</p>
            <a href="/tentang">Tentang</a>
            <a href="/kontak">Kontak</a>
        </main>
    </body>
    </html>
    """)

@app.route("/tentang")
def tentang():
    return "<h1>Tentang Website Saya</h1><a href='/'>Kembali</a>"

@app.route("/kontak")
def kontak():
    return "<h1>Hubungi Kami</h1><a href='/'>Kembali</a>"
