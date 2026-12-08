#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClientSecureBearSSL.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

const char* ssid = "Wifi_Name";
const char* password = "Wifi_Password";

String serialData = "";

int students = 0;
int attendance = 0;

void connectWiFi()
{
  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED)
  {
    delay(500);
  }
}

void fetchWeather()
{
  if (WiFi.status() != WL_CONNECTED)
  {
    return;
  }

  std::unique_ptr<BearSSL::WiFiClientSecure> client(
    new BearSSL::WiFiClientSecure
  );

  client->setInsecure();

  HTTPClient http;

  String url =
    "https://wttr.in/Noida?format=%t+Humidity:%h+Weather:%C";

  http.begin(*client, url);

  int httpCode = http.GET();

  if (httpCode > 0)
  {
    String weather = http.getString();

    weather.trim();

    // For Python Dashboard
    Serial.println(weather);
  }

  http.end();
}

void readPythonData()
{
  while (Serial.available())
  {
    char c = Serial.read();

    if (c == '\n')
    {
      int comma = serialData.indexOf(',');

      if (comma > 0)
      {
        students =
          serialData.substring(0, comma).toInt();

        attendance =
          serialData.substring(comma + 1).toInt();
      }

      serialData = "";
    }
    else
    {
      serialData += c;
    }
  }
}

void showLCD()
{
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("Students:");
  lcd.print(students);

  lcd.setCursor(0, 1);
  lcd.print("Present:");
  lcd.print(attendance);
}

void setup()
{
  Serial.begin(115200);

  lcd.init();
  lcd.backlight();

  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("SMART CLASS");

  lcd.setCursor(0, 1);
  lcd.print("Starting...");

  connectWiFi();

  fetchWeather();

  delay(2000);
}

void loop()
{
  readPythonData();

  showLCD();

  static unsigned long lastWeather = 0;

  if (millis() - lastWeather > 300000)
  {
    fetchWeather();
    lastWeather = millis();
  }

  delay(1000);
}