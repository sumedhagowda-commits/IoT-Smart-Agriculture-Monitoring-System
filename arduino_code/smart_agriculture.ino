#include <DHT.h>

#define DHTPIN 2
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);

const int soilPin = A0;
const int ldrPin = A1;
const int waterPin = A2;
const int relayPin = 8;

void setup()
{
    Serial.begin(9600);

    pinMode(relayPin, OUTPUT);

    dht.begin();
}

void loop()
{
    float temperature = dht.readTemperature();
    float humidity = dht.readHumidity();

    int soil = analogRead(soilPin);
    int light = analogRead(ldrPin);
    int water = analogRead(waterPin);

    bool pumpStatus = false;

    if (soil < 400)
    {
        digitalWrite(relayPin, HIGH);
        pumpStatus = true;
    }
    else
    {
        digitalWrite(relayPin, LOW);
    }

    Serial.println("================================");

    Serial.print("Temperature: ");
    Serial.println(temperature);

    Serial.print("Humidity: ");
    Serial.println(humidity);

    Serial.print("Soil Moisture: ");
    Serial.println(soil);

    Serial.print("Light Intensity: ");
    Serial.println(light);

    Serial.print("Water Level: ");
    Serial.println(water);

    Serial.print("Pump Status: ");
    Serial.println(pumpStatus ? "ON" : "OFF");

    delay(3000);
}