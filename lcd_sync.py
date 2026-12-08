import sqlite3
import serial
import time


def get_counts():

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    students = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM attendance"
    )

    attendance = cursor.fetchone()[0]

    conn.close()

    return students, attendance


students, attendance = get_counts()

esp = serial.Serial(
    "COM3",      # Your ESP8266 port
    115200,
    timeout=1
)

time.sleep(2)

message = f"{students},{attendance}\n"

esp.write(
    message.encode()
)

print(
    f"Sent -> {message}"
)

esp.close()