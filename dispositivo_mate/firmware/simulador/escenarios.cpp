// Simulador del firmware: corre el .ino real con hardware virtual y prueba cada caso de uso.
// Compilar y correr:  python3 correr.py   (o: g++ -std=c++17 -O2 -I. escenarios.cpp -o sim && ./sim ciclo_normal)
#include "Arduino.h"
#include "esp_sleep.h"
[[noreturn]] void esp_deep_sleep_start() { S.durmio = true; throw Dormir{}; }
#include "../dispositivo_mate/dispositivo_mate.ino"

static void apretar(uint64_t desde_ms, uint64_t dura_ms) { S.boton.push_back({desde_ms, desde_ms + dura_ms}); }
static void correr(uint64_t hasta_ms, std::function<bool()> parar = [] { return false; }) {
    try {
        while (S.t < hasta_ms && !parar()) loop();
    } catch (Dormir &) {}
}
static const char *nombre_estado(int e) {
    static const char *n[] = {"REPOSO", "LIMPIANDO", "ESPERA_VUELTA", "CARGANDO", "LISTO", "ERROR_ATASCO", "CALIBRANDO"};
    return n[e];
}
struct Resultado {
    bool ok = true;
    std::string detalle;
    void exigir(bool c, const char *fmt, ...) {
        char b[300]; va_list a; va_start(a, fmt); vsnprintf(b, sizeof b, fmt, a); va_end(a);
        detalle += (c ? "  ✓ " : "  ✗ "); detalle += b; detalle += "\n";
        if (!c) ok = false;
    }
};
#define CERCA(x, y, tol) (std::fabs((x) - (y)) <= (tol))

int main(int argc, char **argv) {
    std::string esc = argc > 1 ? argv[1] : "ciclo_normal";
    Resultado R;
    setup();
    auto en = [](Estado e) { return [e] { return estado == e; }; };

    if (esc == "ciclo_normal") {
        S.tapa_cerrada = [](uint64_t t) { return t < 23000 || t > 26000; };   // la abren para dar vuelta el mate
        apretar(1000, 150);
        correr(28000);
        R.exigir(estado == ESPERA_VUELTA, "después de limpiar espera que den vuelta el mate (%s)", nombre_estado(estado));
        R.exigir(CERCA(S.ms_rotor, 20000, 400), "la limpieza dura 20 s (%.1f s)", S.ms_rotor / 1000.0);
        apretar(28500, 150);
        correr(70000, en(LISTO));
        R.exigir(estado == LISTO, "termina en LISTO (%s)", nombre_estado(estado));
        R.exigir(CERCA(S.servido_g, 30, 1.5), "sirve 30 g (%.1f g)", S.servido_g);
        R.exigir(S.ms_rotor_con_tapa_abierta == 0, "el rotor nunca gira con la tapa abierta");
        R.exigir(S.t < 50000, "ciclo completo en menos de 50 s contando la espera del usuario (%.1f s)", S.t / 1000.0);
    } else if (esc == "limpieza_larga") {
        apretar(1000, 2500);
        correr(60000, en(ESPERA_VUELTA));
        R.exigir(estado == ESPERA_VUELTA, "termina esperando la vuelta (%s)", nombre_estado(estado));
        R.exigir(CERCA(S.ms_rotor, 40000, 800), "la limpieza larga dura 40 s (%.1f s)", S.ms_rotor / 1000.0);
    } else if (esc == "solo_carga") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        apretar(1000, 150);
        correr(40000, en(LISTO));
        R.exigir(estado == LISTO, "sin tapa: solo carga y queda LISTO (%s)", nombre_estado(estado));
        R.exigir(S.ms_rotor == 0, "el rotor no se mueve");
        R.exigir(CERCA(S.servido_g, 30, 1.5), "sirve 30 g (%.1f g)", S.servido_g);
    } else if (esc == "tapa_abierta_limpiando") {
        S.tapa_cerrada = [](uint64_t t) { return t < 8000; };
        apretar(1000, 150);
        correr(15000);
        R.exigir(S.ms_rotor_con_tapa_abierta <= 20, "el rotor para en menos de 20 ms al abrir la tapa (%llu ms)", (unsigned long long)S.ms_rotor_con_tapa_abierta);
        R.exigir(estado == REPOSO, "vuelve a REPOSO (%s)", nombre_estado(estado));
    } else if (esc == "cancelar_carga") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        apretar(1000, 150);
        apretar(5000, 2600);
        correr(20000);
        R.exigir(estado == REPOSO, "manteniendo 2 s se cancela (%s)", nombre_estado(estado));
        R.exigir(S.servido_g < 25, "no completa la dosis (%.1f g)", S.servido_g);
    } else if (esc == "atasco_pasajero") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        S.sinfin_trabado = [](uint64_t t) { return t > 5000 && t < 6500; };
        apretar(1000, 150);
        correr(60000, en(LISTO));
        R.exigir(estado == LISTO, "se destraba solo y termina (%s)", nombre_estado(estado));
        R.exigir(CERCA(S.servido_g, 30, 1.5), "igual sirve 30 g (%.1f g)", S.servido_g);
    } else if (esc == "atasco_permanente") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        S.sinfin_trabado = [](uint64_t t) { return t > 5000; };
        apretar(1000, 150);
        correr(60000, en(ERROR_ATASCO));
        R.exigir(estado == ERROR_ATASCO, "avisa error de atasco (%s)", nombre_estado(estado));
        R.exigir(S.t < 15000, "lo detecta en menos de 10 s (%.1f s)", (S.t - 5000) / 1000.0);
    } else if (esc == "rotor_bloqueado") {
        S.rotor_trabado = [](uint64_t t) { return t > 3000; };
        apretar(1000, 150);
        correr(40000, [] { return estado == ESPERA_VUELTA || estado == ERROR_ATASCO; });
        correr(S.t + 500);
        R.exigir(estado == ERROR_ATASCO, "si el rotor no gira avisa error, no dice que limpió (%s)", nombre_estado(estado));
    } else if (esc == "tolva_vacia") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        S.tolva_g = 12;
        apretar(1000, 150);
        correr(40000, [] { return estado == LISTO || estado == REPOSO || estado == ERROR_ATASCO; });
        correr(S.t + 3000);
        R.exigir(estado != LISTO, "no dice LISTO si la tolva se vació (%s, sirvió %.1f g)", nombre_estado(estado), S.servido_g);
        R.exigir(S.log.find("olva") != std::string::npos, "avisa que falta yerba");
    } else if (esc == "bateria_baja") {
        S.vbat = [](uint64_t) { return 6.5; };
        apretar(1000, 150);
        correr(10000);
        R.exigir(S.ms_rotor == 0 && S.ms_sinfin == 0, "con 6,5 V no arranca ningún motor");
    } else if (esc == "bateria_justa_driver") {
        S.vbat = [](uint64_t) { return 6.8; };
        S.rotor_trabado = [](uint64_t t) { return t > 4000 && t < 4500; };
        apretar(1000, 150);
        correr(30000);
        R.exigir(S.v_min_driver >= 6.5 || S.ms_rotor == 0,
                 "el driver del rotor nunca baja de 6,5 V (si baja, se apaga solo) (mínimo %.2f V)", S.v_min_driver == 99 ? 0.0 : S.v_min_driver);
    } else if (esc == "bateria_limite_ok") {
        S.vbat = [](uint64_t) { return 7.15; };
        S.rotor_trabado = [](uint64_t t) { return t > 4000 && t < 4500; };
        apretar(1000, 150);
        correr(30000, en(ESPERA_VUELTA));
        R.exigir(estado == ESPERA_VUELTA, "con 7,15 V limpia normal (%s)", nombre_estado(estado));
        R.exigir(S.v_min_driver >= 6.5, "y el driver no baja de 6,5 V aunque se trabe (mínimo %.2f V)", S.v_min_driver);
    } else if (esc == "tolva_vacia_desde_el_inicio") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        S.tolva_g = 0;
        apretar(1000, 150);
        correr(40000, [] { return estado == LISTO || estado == REPOSO || estado == ERROR_ATASCO; });
        correr(S.t + 4000);
        R.exigir(estado != LISTO, "no dice LISTO con la tolva vacía (%s)", nombre_estado(estado));
    } else if (esc == "sin_falsas_alarmas") {
        // 6 cargas con yerba, con la velocidad variando +-4 %: nunca debe decir "tolva vacía"
        S.tapa_cerrada = [](uint64_t) { return false; };
        S.tolva_g = 400;
        int listos = 0;
        for (int k = 0; k < 6; k++) {
            S.rpm_sinfin_cargado = 85 * (k % 2 ? 1.04 : 0.96);
            uint64_t t0 = S.t + 1000;
            apretar(t0, 150);
            correr(t0 + 2000, en(CARGANDO));
            correr(t0 + 40000, [] { return estado == LISTO || estado == REPOSO; });
            listos += estado == LISTO;
        }
        R.exigir(listos == 6, "6 de 6 cargas terminan bien (%d)", listos);
    } else if (esc == "cambio_de_dosis") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        apretar(1000, 100); apretar(1250, 100);        // doble toque
        apretar(4000, 150);
        correr(60000, en(LISTO));
        R.exigir(perfil == 2, "el doble toque pasa a la dosis grande (perfil %d)", perfil);
        R.exigir(CERCA(S.servido_g, 40, 2), "sirve 40 g (%.1f g)", S.servido_g);
    } else if (esc == "dormir") {
        correr(200000);
        R.exigir(S.durmio, "se duerme solo");
        R.exigir(CERCA(S.t, 120000, 1000), "a los 2 minutos (%.0f s)", S.t / 1000.0);
    } else if (esc == "calibracion") {
        apretar(1000, 6500);
        correr(60000, [] { return S.t > 8000 && estado == REPOSO; });
        R.exigir(CERCA(S.servido_g, 20 * 1.46, 1.5), "gira 20 vueltas: %.1f g para pesar", S.servido_g);
    } else if (esc == "calibracion_desde_listo") {
        S.tapa_cerrada = [](uint64_t) { return false; };
        apretar(1000, 150);
        correr(40000, en(LISTO));
        double antes = S.servido_g;
        uint64_t t0 = S.t + 1000;
        apretar(t0, 6500);
        correr(t0 + 40000, [t0] { return S.t > t0 + 8000 && estado == REPOSO; });
        R.exigir(CERCA(S.servido_g - antes, 20 * 1.46, 1.5), "también calibra si el equipo quedó en LISTO (%.1f g)", S.servido_g - antes);
    } else if (esc == "espera_sin_respuesta") {
        apretar(1000, 150);
        correr(25000, en(ESPERA_VUELTA));
        correr(100000, en(REPOSO));
        R.exigir(estado == REPOSO, "si nadie da vuelta el mate, vuelve a reposo");
        R.exigir(CERCA(S.t, 21500 + 60000, 2500), "después de 1 minuto (%.0f s)", S.t / 1000.0);
    } else if (esc == "rebote_del_boton") {
        for (int i = 0; i < 6; i++) apretar(1000 + i * 30, 10);
        correr(5000);
        R.exigir(S.ms_rotor == 0 && S.ms_sinfin == 0, "los rebotes cortos del botón no arrancan nada");
    } else if (esc == "uso_seguido") {
        // 5 mates seguidos, sin tocar nada raro
        S.tapa_cerrada = [](uint64_t) { return true; };
        double total = 0;
        for (int k = 0; k < 5; k++) {
            uint64_t t0 = S.t + 1000;
            apretar(t0, 150);
            correr(t0 + 30000, en(ESPERA_VUELTA));
            uint64_t t1 = S.t + 3000;
            apretar(t1, 150);
            correr(t1 + 40000, en(LISTO));
            total += 1;
        }
        R.exigir(estado == LISTO, "5 ciclos seguidos sin errores (%s)", nombre_estado(estado));
        R.exigir(CERCA(S.servido_g, 150, 5), "sirve 150 g en total (%.1f g)", S.servido_g);
        R.exigir(S.tolva_g >= 0 && S.tolva_g < 25, "la tolva queda casi vacía (%.1f g)", S.tolva_g);
    } else {
        printf("escenario desconocido: %s\n", esc.c_str());
        return 2;
    }
    printf("%s|%s|%.1f\n%s", R.ok ? "OK" : "FALLA", esc.c_str(), S.t / 1000.0, R.detalle.c_str());
    if (argc > 2) printf("---- registro ----\n%s", S.log.c_str());
    return R.ok ? 0 : 1;
}
