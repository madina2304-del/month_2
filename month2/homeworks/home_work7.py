import sqlite3

connection = sqlite3.connect("Library.db")
cursor = connection.cursor()

def create_table():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    author TEXT,
    publication_year INTEGER,
    genre TEXT,
    number_of_pages INTEGER,
    number_of_copies INTEGER
    )
    """)
    connection.commit()


def insert_books():
    books = [
        ("1984", "George Orwell", 1949, "Dystopia", 328, 5),
        ("Harry Potter", "J.K Rowling", 1997, "Fantasy", 500, 10),
        ("The Hobbit", "Tolkien", 1937, "Fantasy", 310, 4),
        ("Atomic Hobbit","James Clear",2018,"Self-help", 250, 7 ),
        ("Clean Code", "Robert Martin", 2008, "Programming", 450, 3),
        ("Python Crash Course", "Eric Matthes", 2015, "Programming", 550, 6),
        ("Alchemist", "Paulo Coelho", 1988, "Novel", 200, 8),
        ("Sherlock Holmes", "Arthur Conan Doyle", 1892, "Detective", 350,2),
        ("Rich Dad Poor Dad", "Robert Kiyosaki", 1997, "Finance", 300, 5),
        ("Little Prince", "Antoine de Saint-Exupery", 1943, "Fantasy", 120, 9)
    ]

    cursor.executemany("""
    INSERT INTO books
    (name, author, publication_year, genre, number_of_pages, number_of_copies)
     VALUES(?, ?, ?, ?, ?, ? )
     """, books)

    connection.commit()

if __name__ == "__main__":
    create_table()
    insert_books()

    print("Таблица создана и книги добавлены!")