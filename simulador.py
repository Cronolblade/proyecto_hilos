import threading
import time

pista_largo = 278
largo_total = pista_largo * 4

estado_sistema = {
    "semaforos": {
        "norte": {"pos": 278, "estado": "VERDE"},
        "este":  {"pos": 556, "estado": "ROJO"},
        "sur":   {"pos": 834, "estado": "VERDE"},
        "oeste": {"pos": 1112, "estado": "ROJO"}
    },
    "autos": [
        {"id": 1, "x": 0, "y": 0, "posicion": 100, "color": "blue"},
        {"id": 2, "x": 0, "y": 0, "posicion": 0, "color": "red"}
    ]
}

def calcular_coordenadas(pos):
    if pos < pista_largo:
        return pos, 0
    elif pos < pista_largo * 2:
        return pista_largo, pos - pista_largo
    elif pos < pista_largo * 3:
        return pista_largo - (pos - pista_largo * 2), pista_largo
    else:
        return 0, pista_largo - (pos - pista_largo * 3)

def hilo_auto(idx_auto, velocidad_hilo):
    while True:
        auto = estado_sistema["autos"][idx_auto]
        pos_actual = auto["posicion"]
        puede_avanzar = True

        for clave, sem in estado_sistema["semaforos"].items():
            distancia_al_semaforo = sem["pos"] - pos_actual
            if 0 <= distancia_al_semaforo <= 8 and sem["estado"] == "ROJO":
                puede_avanzar = False
                break

        otro_idx = 1 if idx_auto == 0 else 0
        otro_auto = estado_sistema["autos"][otro_idx]
        dist_entre_autos = (otro_auto["posicion"] - pos_actual) % largo_total
        if 0 < dist_entre_autos < 25:
            puede_avanzar = False

        if puede_avanzar:
            auto["posicion"] = (pos_actual + 2) % largo_total
            x, y = calcular_coordenadas(auto["posicion"])
            auto["x"], auto["y"] = x, y

        time.sleep(velocidad_hilo)

def hilo_semaforos():
    while True:
        estado_sistema["semaforos"]["norte"]["estado"] = "VERDE"
        estado_sistema["semaforos"]["sur"]["estado"] = "VERDE"
        estado_sistema["semaforos"]["este"]["estado"] = "ROJO"
        estado_sistema["semaforos"]["oeste"]["estado"] = "ROJO"
        time.sleep(3)

        estado_sistema["semaforos"]["norte"]["estado"] = "ROJO"
        estado_sistema["semaforos"]["sur"]["estado"] = "ROJO"
        estado_sistema["semaforos"]["este"]["estado"] = "VERDE"
        estado_sistema["semaforos"]["oeste"]["estado"] = "VERDE"
        time.sleep(3)

def iniciar_hilos():
    t_sem = threading.Thread(target=hilo_semaforos, daemon=True)
    t_sem.start()

    t_auto1 = threading.Thread(target=hilo_auto, args=(0, 0.05), daemon=True)
    t_auto1.start()

    t_auto2 = threading.Thread(target=hilo_auto, args=(1, 0.02), daemon=True)
    t_auto2.start()