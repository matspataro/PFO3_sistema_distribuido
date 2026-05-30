# Sistema Distribuido de Tareas - Sockets & ThreadPool

Este módulo implementa una simulación de arquitectura distribuida utilizando Sockets TCP puros en Python. El sistema desacopla la recepción de peticiones del procesamiento pesado mediante un modelo de servidor maestro y un pool de trabajadores concurrentes (Workers).

## Estructura del Proyecto

* `servidor.py`: Servidor maestro que escucha conexiones concurrentes, gestiona los hilos de red y delega el trabajo pesado a un `ThreadPoolExecutor`.
* `cliente.py`: Interfaz de consola que permite enviar tareas personalizadas al cluster y esperar su resolución asíncrona.

## Requisitos Previos

El sistema utiliza únicamente librerías nativas de Python por lo que no requiere la instalación de dependencias externas en el entorno virtual.

## Ejecución del Sistema

Para simular el entorno distribuido, ejecutar los scripts en terminales independientes:

1. **Iniciar el Servidor Master:**
```bash
   python servidor.py
   ```

El servidor quedará escuchando en el puerto 5000 e inicializará un pool de 4 hilos workers activos.

2. **Iniciar el Cliente de Consola:**
```bash
   python cliente.py
   ```

Se pueden abrir múltiples terminales y ejecutar este comando en simultáneo para comprobar la concurrencia.

## Características de la Infraestructura

* **Procesamiento Concurrente:** El servidor maestro no se bloquea al recibir tareas pesadas; cada trabajo se etiqueta con el nombre del hilo (`Worker`) que lo procesó.

---
**Matías Spataro** - Proyecto académico para la Tecnicatura en Desarrollo de Software - IFTS N° 29.