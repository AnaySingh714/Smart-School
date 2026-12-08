import serial
import threading
import sqlite3

weather_data = "🌦 Loading Weather..."


try:

    esp = serial.Serial(
        "COM3",
        115200,
        timeout=1
    )

    print("✅ ESP8266 Connected")

except Exception as e:

    print("❌ ESP8266 Connection Failed")
    print(e)

    esp = None


def send_lcd_data():

    global esp

    if not esp:
        return

    try:

        conn = sqlite3.connect(
            "school.db"
        )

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

        message = (
            f"{students},{attendance}\n"
        )

        esp.write(
            message.encode()
        )

        print(
            f"📺 LCD Sync -> {message}"
        )

    except Exception as e:

        print(
            "LCD Sync Error:",
            e
        )


def read_esp():

    global weather_data

    while True:

        if not esp:
            continue

        try:

            data = (
                esp.readline()
                .decode(errors="ignore")
                .strip()
            )

            if not data:
                continue

            print(data)

            if data.startswith("-----"):
                continue

            if "Weather:" in data:

                formatted = (
                    data
                    .replace(
                        " Humidity:",
                        "\n\n💧 Humidity: "
                    )
                    .replace(
                        " Weather:",
                        "\n\n☁ Weather: "
                    )
                )

                formatted = (
                    "🌡 Temperature: "
                    + formatted
                )

                weather_data = formatted

        except Exception:
            pass


thread = threading.Thread(
    target=read_esp,
    daemon=True
)

thread.start()

try:
    send_lcd_data()
except:
    pass