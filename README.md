# Proyecto de Práctica - Juego del Ahorcado

Juego del ahorcado en Python hecho en equipo para la clase. Yo me encargué de la lógica del juego y ayudé a mis compañeros con partes de su código.

## ¿Qué es esto?

Un juego del ahorcado completo con:
- **Dos modos de juego**: palabras y frases
- **5 categorías**: tecnología, animales, países, frutas, programación
- **Dos dificultades**: fácil y difícil
- **Sistema de pistas**: vocales y consonantes
- **Puntuación avanzada**: tiempo, aciertos, errores
- **Estadísticas**: guardado de partidas y progreso

## Quién hizo qué

- **Nicolo (yo)**: Toda la lógica del juego (`logica.py`) - sistema de pistas, puntuación, victoria/derrota, gestión de intentos. También ayudé a los compañeros con bugs en sus partes.
- **Kapil**: Interfaz de consola (`interfaz.py`) - dibujos del ahorcado, menús, interacción con el usuario
- **Tana**: Gestor de palabras (`gestor_palabras.py`) - carga de archivos JSON, análisis de frecuencia, normalización de texto

## Tecnologías

- Python 3
- JSON (para almacenar palabras, frases y estadísticas)
- Módulos estándar: `time`, `random`, `json`, `os`, `unicodedata`

## Cómo jugar

1. Clonar el repo:
```bash
git clone https://github.com/tu-usuario/ahorcado-python.git
cd ahorcado-python
```

2. Ejecutar el juego:
```bash
python3 interfaz.py
```

3. Seguir las instrucciones en pantalla:
   - Elegir modo (palabra o frase)
   - Seleccionar categoría
   - Elegir dificultad
   - ¡Jugar!

## Estructura

```
ahorcado/
├── interfaz.py          # Interfaz de consola (Kapil)
├── logica.py            # Lógica del juego (Nicolo)
├── gestor_palabras.py   # Gestión de datos (Tana)
├── palabras.json        # Banco de palabras por categoría
├── frases.json          # Banco de frases
├── stats.json           # Estadísticas guardadas
└── README.md
```

## Características principales

### Sistema de pistas (mi parte)
- Primero revela vocales más frecuentes
- Luego consonantes más frecuentes
- Máximo 3 pistas por partida
- Usa análisis de frecuencia de letras

### Sistema de puntuación (mi parte)
- Puntos base por dificultad
- Bonificación por tiempo
- Penalización por errores y pistas
- Bonificación por aciertos

### Modos de juego
- **Palabra**: 6 intentos, palabras individuales
- **Frase**: 12 intentos, frases completas

### Categorías disponibles
- Tecnología (web, algoritmo, framework...)
- Animales (gato, ornitorrinco, salamandra...)
- Países (España, Kazajistán, Madagascar...)
- Frutas (manzana, chirimoya, maracuyá...)
- Programación (python, polimorfismo, lambda...)

## Lo que aprendí

En este proyecto practiqué:
- ✅ Programación orientada a objetos en Python
- ✅ Trabajo en equipo y división de tareas
- ✅ Gestión de archivos JSON
- ✅ Lógica de juego y estados
- ✅ Análisis de frecuencia de letras
- ✅ Sistema de puntuación complejo
- ✅ Ayudar a compañeros a debuggear su código

## Retos implementados

- **Reto 1**: Sistema de pistas inteligente (vocales primero, por frecuencia)
- **Reto 2**: Sistema de puntuación avanzado (tiempo, aciertos, errores, pistas)

## Nota

Es un proyecto educativo de clase. El código tiene comentarios explicando la lógica porque era un requisito del proyecto.

---

Proyecto en equipo para clase de Programación - 2024
