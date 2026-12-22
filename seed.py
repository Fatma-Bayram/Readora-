
import sqlite3
import os

os.makedirs("data", exist_ok=True)

connection = sqlite3.connect("data/readora.db")
cursor = connection.cursor()

with open("schema.sql", "r", encoding="utf-8") as file:
    cursor.executescript(file.read())

books = [
    ("Küçük Prens", "Antoine de Saint-Exupéry", "Klasik", "Dostluk, sevgi ve hayat üzerine unutulmaz bir hikâye."),
    ("Suç ve Ceza", "Fyodor Dostoyevski", "Roman", "İnsan psikolojisini ve vicdanı ele alan klasik eser."),
    ("1984", "George Orwell", "Distopya", "Gözetim toplumu ve özgürlük üzerine etkileyici bir roman."),
    ("Simyacı", "Paulo Coelho", "Macera", "Hayallerinin peşinden giden bir çobanın yolculuğu."),
    ("Harry Potter ve Felsefe Taşı", "J.K. Rowling", "Fantastik", "Büyülü bir dünyaya açılan macera dolu bir hikâye.")
]

cursor.executemany("""
INSERT INTO books (title, author, category, description)
SELECT ?, ?, ?, ?
WHERE NOT EXISTS (
    SELECT 1 FROM books WHERE title = ?
)
""", [(*book, book[0]) for book in books])

connection.commit()
connection.close()

print("Readora veritabanı hazır!")
