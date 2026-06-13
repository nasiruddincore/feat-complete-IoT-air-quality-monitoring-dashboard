#include <WiFi.h>
#include "DHT.h"

// Define pins
#define MQ135_PIN 34
#define DHTPIN 4
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  dht.begin();
  pinMode(MQ135_PIN, INPUT);
}

void loop() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  int gasValue = analogRead(MQ135_PIN);

  Serial.printf("Temp: %.2f C, Humidity: %.2f %%, Air Quality: %d\n", t, h, gasValue);
  
  // Simple Alert Logic
  if (gasValue > 300) {
    Serial.println("ALERT: Hazardous Pollution Level!");
  }
  
  delay(2000);
}