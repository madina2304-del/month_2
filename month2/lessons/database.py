import sqlite3
from multiprocessing import connection


def create_tables(conn):
    conn.execute('''CREATE TABLE IF EXISTS (    ''')
    conn.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,    
        name TEXT,
        age INTEGER,
        city TEXT
    )""")

#CRUD - create(добавление данных) read (получуние данных)
#update(изменение данных) delete(удаление данных)

def add_student(conn, name, age, city):
    print("mame: ", name)
    #добавление данных
    conn.execute("""
    INSERT ONTO STUDENTS (name, age, city) VALUES (? , ? , ?)
    """, (name, age, city)
    )
    conn.commit()

def show_students(conn):
    result = conn.execute("SELECT * FROM students")
    #возвращаем список кортежей-fetchall
    return result.fetchall()


def get_student_by_name(conn, name):
    result = conn.execute("""
        SELECT * FROM students
        WHERE name = ?""",
     (name,))
    return result.fetchall()

def get_student_by_id(conn, id):
    result = conn.execute("""
         SELECT * FROM students
         WHERE id = ?
         """,
        (student_id,))
    return result.fetchone ()



def delete_by_city(conn,city):
    conn.execute("""
    DELETE FROM students
    WHERE city = ?
    """, (city,))
    conn.commit()



def change_student(conn, name, age, city, sdutent_id):
    conn.execute("""
    UPDATE students
    SET name = ?, age = ?, city = ?
    WHERE id = ?""",
    (name , age, city, sdutent_id))
    conn.commit()



if __name__== '__main__':
    connection = sqlite3.connect('database.db')

    create_tables(connection)
   
    add_student(
        connection,
        "Kurmanbek",
        20,
        "Bishkek"
    )

    add_student(
        connection,
        "altynay",
        32,
        "karakol"
    )

    add_student(
        connection,
        "Almaz",
        32,
        "karakol"

    )

     students = show_students(connection)
     print(students)

    print("===filter by name ===")
    students2 = get_student_by_name(connection, "Elena")
    print(students2)
    student = get_student_by_id(connection, 1)
    print(student)

    print("""=== deleting ===""")
    delete_student(connection,)
    students = show_students(connection)
    print(students)

    print("=== update ===")
    change_student(
        connection,
        "Elena",
        35,
        "Bishkek",
        4,
    )
    students = show_students(connection)
    print(students)



    connection.close()