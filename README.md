# Fase 5 - Evaluación Final POA: Fundamentos de Programación (213022)

Solución básica de programación desarrollada en **Python** correspondiente a la evaluación final del curso **Fundamentos de Programación** de la Universidad Nacional Abierta y a Distancia (**UNAD**).

---

## 👤 Datos del Estudiante
* **Autor:** Juan Pablo León Fonseca
* **Programa:** Ingeniería de Sistemas
* **Curso:** Fundamentos de Programación (Código: 213022)
* **Grupo:** 213022A_2204

---

## 📋 Descripción del Problema Seleccionado (Problema 1)
Una matriz almacena datos correspondientes a sesiones de clientes en una plataforma digital con el siguiente formato por fila:  
`[ID del Cliente, Duración de la sesión (en segundos), Número de clics]`

El programa evalúa y clasifica el **nivel de compromiso** de cada sesión aplicando las siguientes reglas de negocio:
* **Alto:** Duración mayor a `180` segundos **Y** número de clics mayor a `8`.
* **Bajo:** Duración menor a `60` segundos **O** número de clics menor a `3`.
* **Medio:** En cualquier otro caso que no cumpla las condiciones anteriores.

---

## 🛠️ Estructura del Proyecto
* `problema1.py`: Contiene el código fuente con la matriz de datos iniciales (6 sesiones), la función modular `clasificarCompromiso()`, el recorrido mediante ciclo `for` y la generación del informe en consola.
* `README.md`: Documentación general del repositorio.

---

## ▶️ Ejecución del Programa
Para ejecutar el script localmente en tu computadora, asegúrate de tener instalado **Python 3** y ejecuta el siguiente comando en la terminal:

```bash
python problema1.py
```

### Ejemplo de salida en consola:
```text
=== INFORME DE COMPROMISO DE CLIENTES ===
Cliente ID_1: Compromiso: Alto
Cliente ID_2: Compromiso: Bajo
Cliente ID_3: Compromiso: Medio
Cliente ID_4: Compromiso: Bajo
Cliente ID_5: Compromiso: Alto
Cliente ID_6: Compromiso: Medio
```
