
from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)

DATABASE = "data/readora.db"


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def home():
    connection = get_db()
    count = connection.execute(
        "SELECT COUNT(*) FROM books"
    ).fetchone()[0]
    connection.close()
    return render_template("index.html", book_count=count)


@app.route("/kitaplar")
def books_page():
    return render_template("kitaplar.html")


@app.route("/ekle")
def add_page():
    return render_template("ekle.html")


@app.route("/hakkinda")
def about_page():
    return render_template("hakkinda.html")


@app.route("/api/kitaplar", methods=["GET"])
def get_books():
    connection = get_db()
    books = connection.execute(
        "SELECT * FROM books ORDER BY id DESC"
    ).fetchall()
    connection.close()

    return jsonify([dict(book) for book in books])


@app.route("/api/kitaplar", methods=["POST"])
def add_book():
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()
    author = data.get("author", "").strip()
    category = data.get("category", "").strip()
    description = data.get("description", "").strip()

    if not title:
        return jsonify({"error": "Kitap adı zorunludur."}), 400

    if not all([author, category, description]):
        return jsonify({"error": "Tüm alanları doldurmalısınız."}), 400

    connection = get_db()
    connection.execute(
        """INSERT INTO books (title, author, category, description)
           VALUES (?, ?, ?, ?)""",
        (title, author, category, description)
    )
    connection.commit()
    connection.close()

    return jsonify({"message": "Kitap başarıyla eklendi!"}), 201


if __name__ == "__main__":
    app.run(debug=True)
