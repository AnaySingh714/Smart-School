import serial
import threading

weather_data = "🌦 Loading Weather..."


try:

    esp = serial.Serial(
        "COM4",
        115200,
        timeout=1
    )

    print("✅ ESP8266 Connected")

except Exception as e:

    print("❌ ESP8266 Connection Failed")
    print(e)

    esp = None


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

            # Ignore empty separator lines
            if data.startswith("-----"):
                continue

            # Format weather nicely
            if "Weather:" in data:

                formatted = (
                    data
                    .replace(" Humidity:", "\n\n💧 Humidity: ")
                    .replace(" Weather:", "\n\n☁ Weather: ")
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