// Hardware virtual para correr el firmware en la computadora (no es parte del equipo).
#pragma once
#include <cstdint>
#include <cmath>
#include <cstdio>
#include <cstdarg>
#include <string>
#include <vector>
#include <map>
#include <functional>
#include <initializer_list>
#define IRAM_ATTR
#define LOW 0
#define HIGH 1
#define INPUT_PULLUP 2
#define RISING 3

struct Sim {
    uint64_t t = 0;                       // ms
    std::map<int, uint32_t> duty;         // pin -> PWM
    std::vector<std::pair<uint64_t, uint64_t>> boton;   // intervalos apretado
    std::function<bool(uint64_t)> tapa_cerrada = [](uint64_t) { return true; };
    std::function<double(uint64_t)> vbat = [](uint64_t) { return 7.8; };
    std::function<bool(uint64_t)> rotor_trabado = [](uint64_t) { return false; };
    std::function<bool(uint64_t)> sinfin_trabado = [](uint64_t) { return false; };
    double tolva_g = 170;                 // yerba en la tolva
    double gpv_real = 1.46;               // gramos por vuelta reales
    double rpm_sinfin_cargado = 85, rpm_sinfin_vacio = 100;
    double rpm_rotor = 130;
    int ppv_sinfin = 7 * 298, ppv_rotor = 11 * 21;
    double frac_r = 0, frac_s = 0;
    double servido_g = 0;                 // yerba que cayó en el mate
    double vueltas_rotor = 0;
    uint64_t ms_rotor_con_tapa_abierta = 0;
    uint64_t ms_rotor = 0, ms_sinfin = 0;
    double v_min_driver = 99;             // tensión mínima vista en el driver del rotor
    bool durmio = false;
    std::string log;
    void (*isr_r)() = nullptr;
    void (*isr_s)() = nullptr;
};
inline Sim S;
struct Dormir {};

inline int dir_motor(int a, int b) {
    uint32_t A = S.duty[a], B = S.duty[b];
    if (A >= 1023 && B >= 1023) return 0;
    if (A > 0 && B == 0) return 1;
    if (B > 0 && A == 0) return -1;
    return 0;
}
inline void paso_1ms() {
    S.t++;
    int dr = dir_motor(6, 7), ds = dir_motor(20, 21);
    if (dr) {
        S.ms_rotor++;
        if (!S.tapa_cerrada(S.t)) S.ms_rotor_con_tapa_abierta++;
        // caída de tensión: el motor del rotor pide ~0,9 A girando y ~2,2 A trabado (Ri de 2 celdas ~0,25 ohm)
        double i = S.rotor_trabado(S.t) ? 2.2 : 0.9;
        double v = S.vbat(S.t) - i * 0.25;
        if (v < S.v_min_driver) S.v_min_driver = v;
        if (!S.rotor_trabado(S.t)) {
            S.frac_r += S.rpm_rotor * S.ppv_rotor / 60000.0;
            S.vueltas_rotor += S.rpm_rotor / 60000.0;
            while (S.frac_r >= 1) { S.frac_r -= 1; if (S.isr_r) S.isr_r(); }
        }
    }
    if (ds) {
        S.ms_sinfin++;
        if (!S.sinfin_trabado(S.t)) {
            double rpm = S.tolva_g > 0 ? S.rpm_sinfin_cargado : S.rpm_sinfin_vacio;
            double vueltas = rpm / 60000.0;
            if (ds > 0 && S.tolva_g > 0) { double g = std::min(S.tolva_g, vueltas * S.gpv_real); S.tolva_g -= g; S.servido_g += g; }
            S.frac_s += rpm * S.ppv_sinfin / 60000.0;
            while (S.frac_s >= 1) { S.frac_s -= 1; if (S.isr_s) S.isr_s(); }
        }
    }
}
inline uint32_t millis() { return (uint32_t)S.t; }
inline void delay(uint32_t ms) { for (uint32_t i = 0; i < ms; i++) paso_1ms(); }
inline int digitalRead(int pin) {
    if (pin == 3) { for (auto &b : S.boton) if (S.t >= b.first && S.t < b.second) return LOW; return HIGH; }
    if (pin == 5) return S.tapa_cerrada(S.t) ? LOW : HIGH;
    return HIGH;
}
inline void pinMode(int, int) {}
inline uint32_t analogReadMilliVolts(int) { return (uint32_t)(S.vbat(S.t) * 33.0 / 133.0 * 1000); }
inline void analogReadResolution(int) {}
inline void attachInterrupt(int pin, void (*f)(), int) { if (pin == 0) S.isr_r = f; else S.isr_s = f; }
inline bool ledcAttach(int, uint32_t, int) { return true; }
inline void ledcWrite(int pin, uint32_t d) { S.duty[pin] = d; }
template <class T> T constrain(T x, T a, T b) { return x < a ? a : (x > b ? b : x); }
struct String {
    std::string s;
    String() {}
    String(const char *c) : s(c) {}
    void trim() {}
    bool startsWith(const char *p) const { return s.rfind(p, 0) == 0; }
    String substring(int i) const { String r; r.s = s.substr(i); return r; }
    float toFloat() const { return std::stof(s); }
};
struct SerialT {
    std::vector<std::string> entrada;
    void begin(int) {}
    int available() { return !entrada.empty(); }
    String readStringUntil(char) { String r(entrada.front().c_str()); entrada.erase(entrada.begin()); return r; }
    void printf(const char *f, ...) {
        char buf[512]; va_list a; va_start(a, f); vsnprintf(buf, sizeof buf, f, a); va_end(a);
        char ts[32]; snprintf(ts, sizeof ts, "[%7.2f s] ", S.t / 1000.0);
        S.log += ts; S.log += buf;
    }
    void println(const char *m) { printf("%s\n", m); }
};
inline SerialT Serial;
