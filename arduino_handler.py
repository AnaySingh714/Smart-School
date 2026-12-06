import serial
import threading

arduino = None

temperature = 0
latest_message = "Arduino Not Connected"


def connect_arduino():

    global arduino
    global latest_message

    try:

        arduino = serial.Serial(
            "COM3",
            9600,
            timeout=1
        )

        latest_message = "Arduino Connected"

        print("✅ Arduino Connected")

        thread = threading.Thread(
            target=read_arduino,
            daemon=True
        )

        thread.start()

    except Exception as e:

        latest_message = "Arduino Not Connected"

        print("❌ Arduino Connection Failed")
        print(e)


def read_arduino():

    global temperature
    global latest_message

    while True:

        if not arduino:
            continue

        try:

            data = (
                arduino.readline()
                .decode(errors="ignore")
                .strip()
            )

            if not data:
                continue

            print(data)

            if data.startswith("TEMP:"):

                value = data.split(":")[1]

                temperature = int(value)

                latest_message = f"{temperature}°C"

            else:

                latest_message = data

        except Exception:
            pass