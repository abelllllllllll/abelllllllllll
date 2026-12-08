#pragma once
#include <map>
#include <string>
inline std::map<std::string, float> PREFS;
struct Preferences {
    void begin(const char *, bool) {}
    float getFloat(const char *k, float d) { return PREFS.count(k) ? PREFS[k] : d; }
    void putFloat(const char *k, float v) { PREFS[k] = v; }
    int getInt(const char *k, int d) { return PREFS.count(k) ? (int)PREFS[k] : d; }
    void putInt(const char *k, int v) { PREFS[k] = (float)v; }
};
