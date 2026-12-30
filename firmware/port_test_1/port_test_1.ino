// Step 1: notice when the MPU6050 is unplugged.
// Wiring: VCC->3V3, GND->GND, SDA->GPIO21, SCL->GPIO22
#include <Wire.h>

const uint8_t ADDR = 0x68;   // MPU6050 with AD0 low
int lastState = -1;          // -1 = not checked yet

bool sensorReplies() {
  Wire.beginTransmission(ADDR);
  return Wire.endTransmission() == 0;
}

void setup() {
  Serial.begin(115200);
  delay(1000);
  Wire.begin(21, 22);
  Wire.setTimeOut(50);       // don't hang if a wire is faulty
  Serial.println("Port 1 test started");
}

void loop() {
  int state = sensorReplies() ? 1 : 0;
  if (state != lastState) {  // print only when something changes
    if (state == 1) Serial.println("Port 1: motion sensor OK");
    else Serial.println("Port 1: motion sensor NOT FOUND - check its 4 wires");
    lastState = state;
  }
  delay(500);
}
