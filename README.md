# README - Programa `Auto` en Python

## Descripción
Este proyecto contiene una clase `Auto` en Python y un menú interactivo por consola que permite al usuario:
- Encender y apagar el auto.
- Acelerar o desacelerar indicando cuántos km/h.
- Ver el estado actual del auto (modelo, color, encendido/apagado y velocidad).

El archivo principal está pensado para ejecutarse con **Python 3** desde la terminal.

---

## Estructura del código
El código tiene dos partes principales:

1. **Clase `Auto`**: define las propiedades y métodos del auto.
2. **Programa principal (menú)**: bucle que muestra opciones al usuario y llama a los métodos de la clase.

---

## Clase `Auto` — explicación paso a paso

### `__init__(self, modelo, color)`
- Es el constructor que se ejecuta cuando creas una instancia de `Auto`.
- Parámetros:
  - `modelo`: cadena que representa el modelo del auto (ej. "Toyota Supra").
  - `color`: cadena que representa el color (ej. "Rojo").
- Variables internas inicializadas:
  - `self.modelo` y `self.color` — guardan los atributos visibles.
  - `self.encendido` — booleano, `False` al iniciar (auto apagado).
  - `self.velocidad` — entero, `0` km/h al iniciar.

### `encender(self)`
- Si `self.encendido` es `False`, lo pone en `True` y muestra un mensaje.
- Si ya estaba encendido, muestra un aviso indicando que ya estaba encendido.
- Lógica: evita encender de nuevo y mantiene coherencia del estado.

### `apagar(self)`
- Sólo apaga el auto si `self.encendido` es `True`.
- Al apagar, además establece `self.velocidad = 0` (no tiene sentido velocidad si está apagado).
- Si ya estaba apagado, muestra un aviso.
- Lógica: asegura que velocidad no quede en un valor incoherente cuando el auto está apagado.

### `acelerar(self, kmh)`
- Parámetro `kmh` (entero): cuántos km/h aumentar.
- Primero comprueba `if self.encendido` — sólo permite acelerar si el auto está encendido.
- Si está encendido: `self.velocidad += kmh`.
- Muestra la velocidad nueva.
- Si está apagado: muestra mensaje de error y no cambia nada.
- Nota: este código no limita velocidad máxima. Se podría añadir una verificación opcional (ej. no pasar 300 km/h).

### `desacelerar(self, kmh)`
- Parámetro `kmh` (entero): cuántos km/h restar.
- Comprueba que el auto esté encendido.
- Si está encendido: `self.velocidad -= kmh` y luego garantiza que `self.velocidad >= 0`.
- Si la resta produce un valor negativo, lo fija en `0`.
- Muestra la velocidad nueva.
- Si está apagado: muestra mensaje de error.

### `ver_estado(self)`
- Muestra por consola:
  - Modelo y color del auto.
  - Si está encendido o apagado.
  - Velocidad actual (km/h).
- Es útil para revisar todas las propiedades en cualquier momento.

---

## Programa principal (menú)
- Crea una instancia del auto:
  ```python
  auto = Auto("Toyota Supra", "Rojo")
  ```
  Puedes cambiar `"Toyota Supra"` y `"Rojo"` por lo que quieras (ej. pedir entrada al usuario para configurarlo).
- Entra en un bucle `while True` que:
  - Muestra opciones numeradas (encender, apagar, acelerar, desacelerar, ver estado, salir).
  - Lee la opción con `input()` y la compara con cadenas `"1"`, `"2"`, etc.
  - Para las opciones de acelerar/desacelerar solicita otro `input()` para los km/h y convierte a `int`.
  - Si el usuario elige `"6"` se rompe el bucle y termina el programa.

### Validaciones básicas
- El menú gestiona opciones no válidas con un mensaje de error.
- No se validan valores no numéricos al convertir `int(input(...))` — si ingresas texto que no es número, el programa lanzará un `ValueError`.
  - Recomendación: envolver la conversión en `try...except` para manejar errores y pedir el valor otra vez.

---

## Cómo ejecutar el programa
1. Asegúrate de tener Python 3 instalado. En la terminal:
   ```
   python --version
   ```
   o
   ```
   python3 --version
   ```
2. Guarda el archivo (por ejemplo `auto.py`) con el código.
3. Abre la terminal en la carpeta donde guardaste `auto.py`.
4. Ejecuta:
   ```
   python auto.py
   ```
   o
   ```
   python3 auto.py
   ```
5. Sigue las instrucciones del menú en la consola.

---

## Posibles mejoras (ideas para practicar)
- Pedir al usuario el `modelo` y `color` al inicio del programa.
- Añadir una **capacidad máxima de velocidad** (por ejemplo 200 km/h).
- Añadir `combustible` y consumir gasolina al acelerar; impedir encender si no hay gasolina.
- Validar que la entrada para km/h sea un número positivo y manejar errores con `try/except`.
- Guardar el historial de acciones en una lista (por ejemplo `["Encendió el auto", "Aceleró 20 km/h"]`).
- Implementar una interfaz gráfica simple con `tkinter` para botones y mostrar estado en pantalla.
- Añadir sonido o animaciones si lo conectas a una interfaz más avanzada.

---

## Ejemplo de uso rápido
1. Ejecutas el programa.
2. Opción 1: `Encender` → el auto se enciende.
3. Opción 3: `Acelerar` → escribes `30` → velocidad = 30 km/h.
4. Opción 4: `Desacelerar` → escribes `10` → velocidad = 20 km/h.
5. Opción 5: `Ver estado del auto` → ves modelo, color, estado y velocidad.
6. Opción 6: `Salir` → termina el programa.

---

## Preguntas frecuentes
- **¿Puedo acelerar si el auto está apagado?** No — el método `acelerar` comprueba `self.encendido`.
- **¿Qué pasa si desacelero más de la velocidad actual?** La velocidad queda en `0` (no negativa).
- **¿Qué pasa si ingreso texto al pedir km/h?** El programa dará un error `ValueError`. Recomendado añadir manejo con `try/except`.

---

Si quieres, guardo este `README.md` en un archivo para que lo descargues. También puedo:
- Generar el archivo `auto.py` listo para ejecutar.
- Añadir manejo de errores y validaciones.
- Transformarlo en una pequeña GUI con `tkinter`.

Dime qué prefieres :)