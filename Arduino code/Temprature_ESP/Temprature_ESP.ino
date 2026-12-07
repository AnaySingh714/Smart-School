#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClientSecureBearSSL.h>

const char* ssid = "Wifi_Name";
const char* password = "Wifi_Pass";

void connectWiFi()
{
  WiFi.begin(ssid, password);

  Serial.print("Connecting to WiFi");

  while (WiFi.status() != WL_CONNECTED)
  {
    delay(500);
    Serial.print(".");
  }

  Serial.println();
  Serial.println("WIFI CONNECTED");
  Serial.print("IP Address: ");
  Serial.println(WiFi.localIP());
}

void setup()
{
  Serial.begin(115200);

  delay(1000);

  connectWiFi();
}

void loop()
{
  if (WiFi.status() == WL_CONNECTED)
  {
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

      Serial.println(weather);
    }
    else
    {
      Serial.println("Weather Fetch Failed");
    }

    http.end();
  }
  else
  {
    Serial.println("WiFi Disconnected");
  }

  delay(10000);
}
