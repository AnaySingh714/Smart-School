import serial
import threading
import requests


def get_weather():

    try:

        response = requests.get(
            "https://wttr.in/Noida?format=%C+%t",
            timeout=5
        )

        return response.text.strip()

    except:

        return "Weather Unavailable"


temperature = 0
latest_message = "Waiting for Arduino..."

try:

    arduino = serial.Serial(
        "COM3",
        9600,
        timeout=1
    )

    print("✅ Arduino Connected")

except Exception as e:

    print("❌ Arduino Connection Failed")
    print(e)

    arduino = None


def read_arduino():

    global temperature
    global latest_message

    while True:

        if not arduino:
            continue

        try:

            data = (
                arduino.readline()
                .decode()
                .strip()
            )

            if not data:
                continue

            print(data)

            if data.startswith("TEMP:"):

                value = data.split(":")[1]

                temperature = int(value)

                latest_message = f"{temperature}°C"

        except Exception as error:

            print(error)


thread = threading.Thread(
    target=read_arduino,
    daemon=True
)

thread.start()