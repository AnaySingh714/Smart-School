int temperature = 20;

void setup()
{
  Serial.begin(9600);
}

void loop()
{
  Serial.print("TEMP:");
  Serial.println(temperature);

  temperature++;

  if (temperature > 35)
  {
    temperature = 20;
  }

  delay(1000);
}