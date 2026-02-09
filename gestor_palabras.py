import json # Sirve para leer el archivo palabras.json y convertirlo en un diccionario de Python y escribir los resultados en stats.json
import random # Usamos random para que el juego no elija siempre la misma palabra.
import os # Sirve para interactuar con el SO y limpiar la pantalla de la consola. Tambíen para encontrar la ruta del archivo json.
import unicodedata # Sirve para normalizar las palabras y eliminar tildes.

class GestorPalabras:

    def __init__(self):
        base_dir = os.path.dirname(__file__)
        
        # Cargar palabras.json (siempre necesario)
        self.ruta_palabras = os.path.join(base_dir, "palabras.json")
        self.palabras = self.cargar_archivo(self.ruta_palabras, "palabras")
        
        # Frases se cargarán bajo demanda cuando se use modo frase
        self.frases = None  # Todavía no cargadas
        self.ruta_frases = os.path.join(base_dir, "frases.json")

    def cargar_archivo(self, ruta, tipo="palabras"):
    # Punto UT05: Gestión de FileNotFoundError.
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"ALERTA: No se encontró {ruta}. Usando diccionario de emergencia para {tipo}.")
            if tipo == "palabras":
                return {"general": {"facil": ["python"], "dificil": ["desarrollo"]}}
            else:  # frases
                return {"general": {"facil": ["el gato come pescado"], "dificil": ["la programacion es divertida"]}}

    def cargar_frases(self):
        #Carga las frases solo cuando se necesitan
        if self.frases is None:
            self.frases = self.cargar_archivo(self.ruta_frases, "frases")

    def normalizar_texto(self, texto):
        # Elimina tildes y convierte a mayúsculas.
        # Esta línea separa la letra de su tilde.
        texto_descompuesto = unicodedata.normalize('NFD', texto)
    
        texto_sin_tildes = "".join(c for c in texto_descompuesto if unicodedata.category(c) != 'Mn' )
    
        return texto_sin_tildes.upper()
    
    def elemento(self, categoria, dificultad, modo="palabra"):
        # Determinar qué datos usar según el modo
        if modo == "frase":
            self.cargar_frases()  # Asegurar que las frases estén cargadas
            datos = self.frases
            tipo_str = "frases"
        else:
            datos = self.palabras
            tipo_str = "palabras"
        
        # Validar categoría
        if categoria not in datos:
            print(f"  Categoría '{categoria}' no encontrada en {tipo_str}. Usando 'general'.")
            if "general" in datos:
                categoria = "general"
            else:
                categoria = list(datos.keys())[0]  # Primera categoría disponible
        
        # Validar dificultad (solo facil o dificil)
        if dificultad not in ["facil", "dificil"]:
            print(f"  Dificultad '{dificultad}' no válida. Usando 'facil'.")
            dificultad = "facil"
        
        # Obtener lista según dificultad
        if dificultad in datos[categoria]:
            lista_elementos = datos[categoria][dificultad]
        else:
            # Si no existe la dificultad, usar 'facil' como fallback
            print(f"  Dificultad '{dificultad}' no encontrada en categoría '{categoria}'. Usando 'facil'.")
            lista_elementos = datos[categoria].get("facil", [])
        
        # Si la lista está vacía, usar elemento por defecto
        if not lista_elementos:
            print(f"  Lista vacía para {categoria}/{dificultad}. Usando elemento por defecto.")
            if modo == "palabra":
                elemento_elegido = "PYTHON"
            else:
                elemento_elegido = "EL GATO COME PESCADO"
        else:
            elemento_elegido = random.choice(lista_elementos)
        
        return self.normalizar_texto(elemento_elegido)

    #CODIGO NUEVO USANDO OBTENER ELEMENTO
    def palabra(self, categoria, dificultad):
        #Obtenemos la palabra usando la funcion obnener elemento
        return self.elemento(categoria, dificultad, "palabra")
    
    def guardar_stats(self, jugador, tiempo, intentos, victoria, modo="palabra"):
        # Se registra el resultado de la partida en un archivo stats.json externo. Reto 1.
        archivo = "stats.json"

        nueva_entrada = {"jugador": jugador,"tiempo": tiempo, "errores": intentos,"resultado": "Victoria" if victoria else "Derrota",
            "modo": modo, "fecha": os.popen('date /t' if os.name == 'nt' else 'date').read().strip()
        }

        try:
            if os.path.exists(archivo):
                with open(archivo, "r", encoding="utf-8") as f:
                    historial = json.load(f)
            else:
                historial = []
        except:
            historial = []

        historial.append(nueva_entrada)

        # Guardamos con encoding utf-8 para evitar errores de caracteres
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(historial, f, indent=4)

    def analizar_frecuencia(self, palabra):
        # Reto 1 y 2: Analiza la frecuencia de cada letra en la palabra. 
        # Devuelve una lista de letras ordenadas de mayor a menor frecuencia.
        frecuencia = {}
        for letra in palabra:
            # Si la letra ya está en el diccionario, suma 1. Si no, empieza en 0 y suma 1.
            frecuencia[letra] = frecuencia.get(letra, 0) + 1
        
        # Ordenamos las letras: primero las que más aparecen.
        letras_ordenadas = sorted(frecuencia, key=frecuencia.get, reverse=True)
        return letras_ordenadas

#AÑADIDO PARA FUNCIONAMIENTO DE LA PISTA INTELIGENTE!!!
    def todas_las_palabras(self):
       #Retorna una lista con TODAS las palabras de todas las categorías y dificultades,   normalizadas (sin tildes, mayúsculas).

        todas = []
        
        for categoria in self.palabras.values():  # Recorre cada categoría
            for dificultad in ["facil", "dificil"]:  # Recorre cada dificultad
                if dificultad in categoria:  # Recorre cada palabra
                    for palabra in categoria[dificultad]:
                        todas.append(self.normalizar_texto(palabra))

        return todas
    
  #Filtra una lista de palabras por longitud específica.
    def filtrar_palabras_por_longitud(self, palabras, longitud):

        return [p for p in palabras if len(p) == longitud]
    
    #AÑADIDO NUEVO PARA EL NUEVO MODO FRASES
    def todas_las_frases(self):

        self.cargar_frases()  # Asegurar carga
        todas = []
        
        for categoria in self.frases.values():
            for dificultad in ["facil", "dificil"]:
                if dificultad in categoria:
                    for frase in categoria[dificultad]:
                        todas.append(self.normalizar_texto(frase))
        
        return todas
    #AÑADIDO NUEVO DECORADOR PARA COMPATIBILIDAD IMPORTANTE NOMBRARLO EN PRESENTACION/INFORME!!!
    @property
    def datos(self):
        #Propiedad para mantener compatibilidad con código que usa self.datos
        return self.palabras
    
    def mostrar_estadisticas_globales(self):
            #Calcula estadísticas globales Reto 1
            archivo = "stats.json"
            
            try:
                with open(archivo, "r", encoding="utf-8") as f:
                    partidas = json.load(f)
            except:
                return None
            
            if not partidas:
                return None
            
            total = len(partidas)
            victorias = sum(1 for p in partidas if p['resultado'] == 'Victoria')
            promedio_intentos = sum(p['errores'] for p in partidas) / total
            tiempo_rapido = min(p['tiempo'] for p in partidas if p['resultado'] == 'Victoria')
            
            return {'total': total,
                'victorias': victorias,'porcentaje': round((victorias / total) * 100, 2),
                'promedio': round(promedio_intentos, 2),'record': round(tiempo_rapido, 2)
                }