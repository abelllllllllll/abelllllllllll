#pragma once
#define ESP_GPIO_WAKEUP_GPIO_LOW 0
struct Dormir;
inline void esp_deep_sleep_enable_gpio_wakeup(unsigned long long, int) {}
[[noreturn]] void esp_deep_sleep_start();
