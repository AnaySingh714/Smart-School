import serial
import sqlite3

esp = serial.Serial(
    "COM3",
    115200
)

conn = sqlite3.connect(
    "school.db"
)

cursor = conn.cursor()

cursor.execute(
    "SELECT COUNT(*) FROM students"
)

student_count = cursor.fetchone()[0]

conn.close()

esp.write(
    f"{student_count}\n".encode()
)

print(
    f"Sent Student Count: {student_count}"
)