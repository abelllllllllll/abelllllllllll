#pragma once
#include <cstdint>
#define NEO_GRB 0
#define NEO_KHZ800 0
struct Adafruit_NeoPixel {
    uint32_t px[12] = {0};
    Adafruit_NeoPixel(int, int, int) {}
    void begin() {}
    void show() {}
    void setBrightness(int) {}
    void setPixelColor(int i, uint32_t c) { if (i >= 0 && i < 12) px[i] = c; }
    uint32_t Color(uint8_t r, uint8_t g, uint8_t b) { return ((uint32_t)r << 16) | ((uint32_t)g << 8) | b; }
};
