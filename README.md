# Proyecto Hilos - Simulador Concurrente con Flask

Este proyecto es una simulación visual y concurrente en Python que ilustra el uso de **hilos (threads)** y mecanismos de sincronización (mediante el uso de candados/Locks). Utiliza el framework **Flask** para servir una interfaz web interactiva que muestra el estado de la simulación en tiempo real.

## 🚀 Idea General del Proyecto

El sistema recrea un trazado bidimensional (una pista) en el que circulan varios "autos". Cada auto es gestionado por un hilo de ejecución independiente ( hreading.Thread()) que avanza iterativamente calculando sus próximas coordenadas y simulando tener su propia velocidad.

Para asegurar el orden y evitar errores de colisión por condiciones de carrera o uso compartido de recursos:

1. **Exclusión Mutua (Locks):** En cada cruce o zona crítica (representados por semáforos en el norte, sur, este y oeste), se ha dispuesto un candado ( hreading.Lock()). Antes de cruzar, un hilo auto adquiere el bloqueo (acquire()), cerrando la pasada (se cambia a estado "ROJO") y al salir, libera la zona (
   elease()), regresando a "VERDE".
2. **Prevención de Colisiones (Distancia):** Adicionalmente, se controla la distancia entre los elementos para evitar que choquen si un auto es más veloz que el anterior.
3. **Sincronización Cliente-Servidor:** El backend alimenta el frente a través de un endpoint HTTP (/datos), y desde allí, la interfaz web solicita recurrentemente el estado actualizado.

## 📂 Estructura del Proyecto

- app.py: Servidor Flask que arranca los hilos en segundo plano al ejecutar el programa.
- simulador.py: Contiene el núcleo multihilo (hilo_auto), el entorno virtual, gestión de _Mutexes_ y el estado global.
-     emplates/index.html: Responsable de graficar el estado y traer los datos en tiempo real mediante fetch.
- static/style.css: Posee los estilos de las pistas, colores y distribución visual.

## 🛠️ Requisitos Previos

Necesitarás tener instaladom **Python 3.x** y la librería **Flask**.
Para instalar dependencias ejecuta:
`pip install flask`

## ⚙️ Comando de Ejecución

Para levantar la simulación y el servidor, ejecuta desde la consola en la raíz de la carpeta del proyecto:

`python app.py`

Al mostrarse en consola que la estructura está lista, puedes abrir tu navegador y visualizar la ejecución accediendo a la URL mostrada (generalmente [http://127.0.0.1:5000](http://127.0.0.1:5000)).
