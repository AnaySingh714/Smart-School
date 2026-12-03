import sqlite3

DATABASE_NAME = "school.db"


# ====================================================
# CONNECTION
# ====================================================

def get_connection():
    return sqlite3.connect(
        DATABASE_NAME,
        timeout=10
    )


# ====================================================
# CREATE DATABASE
# ====================================================

def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    # ---------------- STUDENTS ----------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        class_name TEXT NOT NULL,
        rfid_uid TEXT UNIQUE,
        rating INTEGER DEFAULT 5
    )
    """)

    # ---------------- ATTENDANCE ----------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date_time TEXT,
        FOREIGN KEY(student_id)
        REFERENCES students(id)
    )
    """)

    # ---------------- ADMINS ----------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admins(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # ---------------- SENSORS ----------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        temperature REAL,
        recorded_at TEXT
    )
    """)

    # ---------------- DEFAULT ADMIN ----------------

    cursor.execute("""
    INSERT OR IGNORE INTO admins
    (
        id,
        username,
        password
    )
    VALUES
    (
        1,
        'SCMS',
        'SmartClassroom'
    )
    """)

    conn.commit()
    conn.close()


# ====================================================
# STUDENTS
# ====================================================

def add_student(
    name,
    class_name,
    rfid_uid,
    rating
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO students
    (
        name,
        class_name,
        rfid_uid,
        rating
    )
    VALUES (?, ?, ?, ?)
    """,
    (
        name,
        class_name,
        rfid_uid,
        rating
    ))

    conn.commit()
    conn.close()


def get_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM students
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_student_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM students
    """)

    count = cursor.fetchone()[0]

    conn.close()

    return count


def delete_student(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()


def get_top_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        name,
        class_name,
        rating
    FROM students
    ORDER BY rating DESC
    LIMIT 3
    """)

    students = cursor.fetchall()

    conn.close()

    return students


def get_average_rating():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT AVG(rating)
    FROM students
    """)

    result = cursor.fetchone()[0]

    conn.close()

    if result is None:
        return 0

    return round(result, 1)


# ====================================================
# ATTENDANCE
# ====================================================

def mark_attendance(
    student_id,
    date_time
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO attendance
    (
        student_id,
        date_time
    )
    VALUES (?, ?)
    """,
    (
        student_id,
        date_time
    ))

    conn.commit()
    conn.close()


def get_attendance():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM attendance
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_attendance_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM attendance
    """)

    count = cursor.fetchone()[0]

    conn.close()

    return count


# ====================================================
# LOGIN
# ====================================================

def check_login(
    username,
    password
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM admins
    WHERE username=? AND password=?
    """,
    (
        username,
        password
    ))

    user = cursor.fetchone()

    conn.close()

    return user


# ====================================================
# SENSOR DATA
# ====================================================

def save_sensor_data(
    temperature,
    recorded_at
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO sensors
    (
        temperature,
        recorded_at
    )
    VALUES (?, ?)
    """,
    (
        temperature,
        recorded_at
    ))

    conn.commit()
    conn.close()


def get_latest_sensor_data():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM sensors
    ORDER BY id DESC
    LIMIT 1
    """)

    data = cursor.fetchone()

    conn.close()

    return data