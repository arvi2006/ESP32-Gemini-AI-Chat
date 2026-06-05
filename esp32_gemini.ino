#include <Arduino.h>
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>

const char* ssid = "Your SSID";
const char* password = "Your Password";

const char* GEMINI_API_KEY = "YOUR_API_KEY";

String userInput = "";

void setup() {
  Serial.begin(115200);

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);

  Serial.print("Connecting to WiFi");

  while (WiFi.status() != WL_CONNECTED) {
    delay(1000);
    Serial.print(".");
  }

  Serial.println("\nConnected!");
  Serial.print("IP Address: ");
  Serial.println(WiFi.localIP());
}

void loop() {

  Serial.println("\nAsk your question:");

  while (!Serial.available());

  userInput = Serial.readStringUntil('\n');
  userInput.trim();

  if (userInput.length() == 0)
    return;

  Serial.print("You asked: ");
  Serial.println(userInput);

  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("WiFi disconnected!");
    return;
  }

  WiFiClientSecure client;
  client.setInsecure();

  HTTPClient https;

  String url =
      "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key="
      + String(GEMINI_API_KEY);

  if (https.begin(client, url)) {

    https.addHeader("Content-Type", "application/json");

    DynamicJsonDocument req(1024);

    req["contents"][0]["parts"][0]["text"] = userInput;

    String payload;
    serializeJson(req, payload);

    int httpCode = https.POST(payload);

    if (httpCode == 200) {

      String response = https.getString();

      DynamicJsonDocument doc(16384);

      DeserializationError error =
          deserializeJson(doc, response);

      if (error) {
        Serial.println("JSON Parse Error");
        https.end();
        return;
      }

      String answer = "";

      JsonArray candidates = doc["candidates"];

      if (!candidates.isNull() && candidates.size() > 0) {

        JsonArray parts =
            candidates[0]["content"]["parts"];

        if (!parts.isNull() && parts.size() > 0) {

          answer = parts[0]["text"].as<String>();
        }
      }

      Serial.println("\nAnswer:");
      Serial.println(answer);

    } else {

      Serial.print("HTTP Error: ");
      Serial.println(httpCode);

      Serial.println(https.getString());
    }

    https.end();

  } else {

    Serial.println("HTTPS Connection Failed");
  }

  delay(2000);
}
