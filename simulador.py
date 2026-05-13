import threading
import time

pista_largo = 278
largo_total = pista_largo * 4

candados_semaforos = {
    "norte": threading.Lock(),
    "este": threading.Lock(),
    "sur": threading.Lock(),
    "oeste": threading.Lock()
}

estado_sistema = {
    "semaforos": {
        "norte": {"pos": 278, "estado": "VERDE"},
        "este":  {"pos": 556, "estado": "VERDE"},
        "sur":   {"pos": 834, "estado": "VERDE"},
        "oeste": {"pos": 1112, "estado": "VERDE"}
    },
    "autos": [
        {"id": 1, "x": 0, "y": 0, "posicion": 800, "color": "blue"},
        {"id": 2, "x": 0, "y": 0, "posicion": 0, "color": "red"}
    ]
}

def calcular_coordenadas(pos):
    '''
    Función que determina que lado de la pista corresponde
    a la posición dada y devuelve las coordenadas x, y para ese punto
    1.- Primera validación: Parte superior
    2.- Segundo validación: Parte derecha
    3.- Tercera validación: Parte inferior
    4.- Cuarta validación: Parte izquierda
    '''
    if pos < pista_largo:
        return pos, 0
    elif pos < pista_largo * 2:
        return pista_largo, pos - pista_largo
    elif pos < pista_largo * 3:
        return pista_largo - (pos - pista_largo * 2), pista_largo
    else:
        return 0, pista_largo - (pos - pista_largo * 3)

def hilo_auto(idx_auto, velocidad_hilo):
    '''
    Controla el ciclo de vida y movimiento de un auto (hilo) en la pista.
    Comportamiento clave:
    1. Sincronización (Mutex): Aplica exclusión mutua en las intersecciones.
       Adquiere el candado antes de cruzar y lo libera al salir.
    2. Prevención de Colisiones: Detiene el avance si detecta que está
       a punto de chocar con el vehículo delantero.
    3. Movimiento Circular: Actualiza constantemente sus coordenadas 2D
       basándose en un circuito cerrado.
    4. Planificación: Cede el procesador usando la pausa (velocidad_hilo),
       lo que simula su nivel de prioridad.
    '''
    candado_actual = None

    while True:
        auto = estado_sistema["autos"][idx_auto]
        pos_actual = auto["posicion"]
        puede_avanzar = True

        for clave, sem in estado_sistema["semaforos"].items():
            candado_real = candados_semaforos[clave]

            dist_para_llegar = (sem["pos"] - pos_actual) % largo_total
            dist_pasada = (pos_actual - sem["pos"]) % largo_total

            if 0 <= dist_para_llegar <= 8 and candado_actual is None:
                candado_real.acquire()
                candado_actual = candado_real
                sem["estado"] = "ROJO"

                if idx_auto == 0 or idx_auto == 1:
                    time.sleep(2)

            elif 5 <= dist_pasada <= 20 and candado_actual == candado_real:
                candado_real.release()
                candado_actual = None
                sem["estado"] = "VERDE"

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

def iniciar_hilos():
    """
    Función para iniciar los hilos del simulador
    target: función que se ejecutará en el hilo
    args: tupla de argumentos para la función target
    daemon: ejecución en segundo plano, el hilo se cerrará al finalizar el programa principal
    """
    t_auto1 = threading.Thread(target=hilo_auto, args=(0, 0.05), daemon=True)
    t_auto1.start()

    t_auto2 = threading.Thread(target=hilo_auto, args=(1, 0.03), daemon=True)
    t_auto2.start()