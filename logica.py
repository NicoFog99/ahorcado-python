#Logica Nicolo Foglino
import time
import random
import sys

class LogicaJuego:
    def __init__(self, gestor_palabras, categoria="general", dificultad="facil", jugador="Jugador1", modo="palabra"):
        #Clase Tana
        self.gestor = gestor_palabras
        self.categoria = categoria
        self.dificultad = dificultad
        self.jugador = jugador
        self.modo = modo
        # palabra secreta usando función de Tana
        self.palabra_secreta = self.gestor.elemento(categoria, dificultad, modo)
        # cosas basicas del estado del juego
        self.letras_adivinadas = set()
        self.letras_falladas = set()
        self.intentos = 0
        if modo == "palabra":
            self.max_intentos = 6  # Ahorcado tradicional: 6 partes
            self.total_etapas = 12  # 6 intentos × 2 etapas
        else:  # modo == "frase"
            self.max_intentos = 12  # Más intentos para frases
            self.total_etapas = 12  # 1 intento = 1 etapa
        #tiempo
        self.tiempo_inicio = time.time()
        self.tiempo_final = None  
        #puntuación
        self.puntuacion = 0
        self.mult_dificultad = { 'facil': 1.0, 'dificil': 2.0 }
        #pistas
        self.pistas_usadas = 0
        self.max_pistas = 3
        # Estadísticas avanzadas Reto 2
        self.estadisticas = {'total_letras_intentadas': 0, 'aciertos': 0, 'errores': 0, 'tiempo_total': 0,
            'porcentaje_aciertos': 0.0, 'pistas_vocales_usadas': 0, 'pistas_consonantes_usadas': 0}
    

    #Comprobar si la letra ya fue usada
    def intentar_letra(self, letra):
        letra = letra.upper()
        
        # aqui comprobamos si ya se uso la letra antes para no penalizar al usuario por repetir
        if letra in self.letras_adivinadas or letra in self.letras_falladas:
            return False, f"Ya intentaste la letra {letra}"
        
        #  Suma si no se ha intentado
        self.estadisticas['total_letras_intentadas'] += 1
        
        # Comprueba si está en la palabra, añadiendola al conjunto si esta en la palabra
        if letra in self.palabra_secreta:
            self.letras_adivinadas.add(letra)
            self.estadisticas['aciertos'] += 1 #Suma uno a aciertos
            self.actualizar_porcentaje_aciertos() #Actualiza el porcentaje de letras acertadas para las estadisticas
            return True, f"¡Correcto! La letra {letra} está en la palabra" #devuelve el valor True y  un mensaje
        #Si no esta en la palabra ejecuta
        else: 
            self.letras_falladas.add(letra) 
            self.intentos += 1
            self.estadisticas['errores'] += 1 # añade a estadisticas
            self.actualizar_porcentaje_aciertos()
            intentos_restantes = self.max_intentos - self.intentos
            return False, f"Oh no, {letra} no está. Te quedan {intentos_restantes} intentos. ¡Sigue intentando!"
    
    #Comprueba si ha adivinado todas las letras
    def victoria(self):
        for letra in self.palabra_secreta:
            if letra.isalpha() and letra not in self.letras_adivinadas:
                return False
        return True
    #Comprueba si ha superado los intentos disponibles
    def derrota(self):
        return self.intentos >= self.max_intentos
    
    # Sistema pistas vocal y luego consonante Reto 1

    #Pista para vocal
    def pista_vocal(self):
        if self.pistas_usadas >= self.max_pistas:
            return {'exito': False, 'msj': 'No tienes más pistas disponibles'}
        try: #bloque try para manejo de errores
            # Usar análisis de frecuencia de Tana
            letras_frecuentes = self.gestor.analizar_frecuencia(self.palabra_secreta)
            vocales = {'A', 'E', 'I', 'O', 'U'}
            
            # Buscar vocal no adivinada por frecuencia
            for letra in letras_frecuentes:
                if letra in vocales and letra not in self.letras_adivinadas and letra not in self.letras_falladas:
                    # Revelar la vocal
                    self.letras_adivinadas.add(letra)
                    self.pistas_usadas += 1
                    self.estadisticas['pistas_vocales_usadas'] += 1
                    
                    return { 'msj': f"Pssst… una ayuda: la letra '{letra}' está en la palabra.",
                            'exito': True, 'letra_revelada': letra,'tipo': 'vocal', 'pistas_restantes': self.max_pistas - self.pistas_usadas}
            return {'exito': False, 'mensaje': 'No hay más vocales por revelar'}
            
        except Exception as err:
            return {'exito': False, 'mensaje': 'Error al procesar la pista'}#si hay errores o palabras vacias

    #Pista consonante
    def pista_consonante(self):
         #No se ejecuta si el usuario no tiene mas pistas
        if self.pistas_usadas >= self.max_pistas:
            return {'exito': False, 'msj': 'No tienes más pistas disponibles'}
        try: #bloque try para manejo de errores   
            # Usamos el analisis de frecuencia de Tana para encontrar las letras mas
            letras_frecuentes = self.gestor.analizar_frecuencia(self.palabra_secreta)
            consonantes = set('BCDFGHJKLMNÑPQRSTVWXYZ')
            
            # Buscar consonante no adivinada por frecuencia
            for letra in letras_frecuentes:
                if letra in consonantes and letra not in self.letras_adivinadas and letra not in self.letras_falladas:
                    self.pistas_usadas += 1
                    self.estadisticas['pistas_consonantes_usadas'] += 1
                    self.letras_adivinadas.add(letra)
                    
                    return {'msj': f"Pssst… una ayuda: la letra '{letra}' está en la palabra.", 'exito': True, 'letra': letra,
                        'pistas_restantes': self.max_pistas - self.pistas_usadas,
                        'tipo': 'consonante',}
        except Exception as err:
            return {'valido': False, 'mensaje': 'Error al procesar la pista'}# Si hay algún error
    
    #Union sistema pistas reto 1
    def mostrar_pista_final(self): #Si hay vocales, primero muestra las vocales Reto 1
        pista_vocal = self.pista_vocal()

        if pista_vocal and pista_vocal['exito']:
            return pista_vocal
        
        else:
            pista_consonante = self.pista_consonante()#Si no hay vocales, muestra la consonate mas repetida
            return pista_consonante
    
    # Sistema de puntuacion avanzada Reto 2
    
    #Funcion para calcular el total de la puntuacion
    def calcular_puntuacion(self): 
        tiempo = time.time() - self.tiempo_inicio
        # primero vemos si gano o perdio
        if self.victoria():
            puntos = self.puntos_victoria(tiempo)
        elif self.derrota():
            puntos = self.puntos_derrota()
        else:
            # Puntos durante la partida
            puntos = self.puntos_jugando()
        
        self.puntuacion = max(0, int(puntos)) #Evita numeros  negativos           
        return self.puntuacion
    #puntos si hemos ganad    
    def puntos_victoria(self, tiempo):
        # Base según dificultad y modo
        if self.modo == "palabra":
            base = {'facil': 300, 'dificil': 700}[self.dificultad]
            bon_rapidez = 200
            tiempo_penalizacion = 120  # 2 min
            multi_modo = 1.0
        else:  # modo  fras
            # Frases dan más puntos base
            base = {'facil': 800, 'dificil': 1500}[self.dificultad]
            bon_rapidez = 300
            tiempo_penalizacion = 180  # 3 min
            multi_modo = 1.5
        
        # Calculo bonificaciones
        bon_intentos = (self.max_intentos - self.intentos) * 30 
        bon_rapidez = max(0, bon_rapidez - int(tiempo / 2)) # Calculo bonificacion por rapidez
        bon_sin_pistas = 500 if self.pistas_usadas == 0 else 0 #Bonificacion plana para partida sin pistas
        
        # Penalizaciones
        pen_pistas = self.pistas_usadas * 30 
        pen_tiempo = int(tiempo / 10) if tiempo > tiempo_penalizacion else 0
        
        puntos = base + bon_intentos + bon_rapidez + bon_sin_pistas
        puntos -= pen_pistas + pen_tiempo # puntuacion con descuento de las penalizaciones
        
        # Multiplicador dificultad
        puntos *= self.mult_dificultad[self.dificultad]

        # Multiplicador modo
        puntos *= multi_modo
        
        return puntos
    
    #puntos si perdemos
    def puntos_derrota(self):
        # Base según dificultad y modo
        if self.modo == "palabra":
            base = {'facil': 300, 'dificil': 700}[self.dificultad]
        else:  # modo frase
            base = {'facil': 800, 'dificil': 1500}[self.dificultad]
        
        # Puntos por derrota
        puntos = max(0, int(base * 0.2)) #Evitamos puntuaciones negativas
        puntos += len(self.letras_adivinadas) * 10
        puntos -= self.intentos * 15

        # En modo frase, dar más puntos por letras adivinadas
        if self.modo == "frase":
            puntos += len(self.letras_adivinadas) * 5  # Extra por frases
        
        return puntos

    #Puntos mientras se esta jugando la partida por si queremos salir de la apliacion
    def puntos_jugando(self):
        # Base según dificultad y modo
        if self.modo == "palabra":
            base = {'facil': 300, 'dificil': 700}[self.dificultad]
        else:
            base = {'facil': 800, 'dificil': 1500}[self.dificultad]
        
        porcentaje = self.porcentaje_adivinado()
        if self.modo == "palabra":
            return int((porcentaje / 100) * base * 0.5)
        else:  # modo frase
            return int((porcentaje / 100) * base * 0.6)  # Más puntos parciales por modo frase
    
    # Etapas detalladas del ahorcado reto 2. Mas de 10 etapas
    
    def etapa_ahorcado(self):
        # Reto 2: Más de 10 etapas (12 etapas totales)
        if self.modo == "palabra":
            return min(self.intentos * 2, 11)  # 6 intentos × 2 = 12 etapas
        else:  # modo frase
            return min(self.intentos, 11)  # 12 intentos = 12 etapas
        

    
    # Metodos estadisticas avanzadas reto 2
    
    def actualizar_porcentaje_aciertos(self):
        total = self.estadisticas['total_letras_intentadas']
        aciertos = self.estadisticas['aciertos']
        #evitamos que sea 0 o negativo, dividimos el total de los aciertos y el total de las letras intentadas y multiplicamos por 100 para obtener el porcentaje
        if total > 0:
            self.estadisticas['porcentaje_aciertos'] = (aciertos / total) * 100
        else:
            self.estadisticas['porcentaje_aciertos'] = 0.0
    

    #Porcentage global de aciertos en todas las partidas
    def porcentaje_adivinado(self):
        palabra_limpia = self.palabra_uni(self.palabra_secreta)
        letras_unicas  = len(set(palabra_limpia))
        if letras_unicas > 0:
            return (len(self.letras_adivinadas) / letras_unicas) * 100
        return 0
    #Estadisticas completas para estadisticas avanzadas
    def stat_completo(self):
        tiempo_actual = time.time()
        self.estadisticas['tiempo_total'] = tiempo_actual - self.tiempo_inicio
        
        # Copiar estadísticas base
        resultado = self.estadisticas.copy()
        
        # Añadir estadísticas adicionales
        resultado['palabra_adivinada_porciento'] = self.porcentaje_adivinado()
       
        palabra_li = self.palabra_uni(self.palabra_secreta) 
        resultado['letras_unicas'] = len(set(palabra_li)) 
        resultado['eficiencia'] = self.calcular_eficiencia() 
        return resultado
    #Limpiamos la palabra dejamos solo letras unidas para calcular porcentajes de aciertos (las frases con " " y los guinoes no deberian de contar)
    def palabra_uni(self, palabra):
        palabra_limpia = palabra.replace(' ', '').replace('-', '')
        return palabra_limpia
    
    def calcular_eficiencia(self):
        aciertos = self.estadisticas['aciertos']
        total = self.estadisticas['total_letras_intentadas']

        
        if total == 0:
            return 0
        return (aciertos / total) * 100
    
    
    # Metodos para Kapi!!!
    
    def get_estado(self):
        tiempo_actual = time.time()
        tiempo_transcurrido = tiempo_actual - self.tiempo_inicio
        self.estadisticas['tiempo_total'] = tiempo_transcurrido
        estado = {'palabra_secreta': self.palabra_secreta if (self.victoria() or self.derrota()) else None, 'letras_adivinadas': self.letras_adivinadas,
            'letras_incorrectas': self.letras_falladas, 'intentos_fallidos': self.intentos, 'max_intentos': self.max_intentos, 'ganado': self.victoria(), 'perdido': self.derrota(),}
        #informacion de juego
        estado['categoria'] = self.categoria
        estado['dificultad'] = self.dificultad
        estado['modo'] = self.modo
        estado['etapa_ahorcado'] = self.etapa_ahorcado()
        estado['total_etapas'] = self.total_etapas
        # pistas y puntuacionn
        estado['pistas_usadas'] = self.pistas_usadas
        estado['pistas_restantes'] = self.max_pistas - self.pistas_usadas
        estado['puntuacion_actual'] = self.calcular_puntuacion()
        estado['tiempo_transcurrido'] = round(tiempo_transcurrido, 2)
        #stats adicionales
        estado['multiplicador_dificultad'] = self.mult_dificultad.get(self.dificultad, 1.0)
        estado['estadisticas'] = self.stat_completo()
        estado['porcentaje_adivinado'] = self.porcentaje_adivinado()
        return estado
    
    #Modo pista con deteccion de patrones reto 2
    def pista_inteligente(self):
        if not self.pistas_usadas < self.max_pistas:
            return {'exito': False, 'msj': 'No tienes más pistas disponibles'}
        
        # crear patron con * para letras que faltan
        patron = ""
        for letra in self.palabra_secreta:
            if letra == " ":
                patron += " "
            elif letra in self.letras_adivinadas:
                patron += letra
            else:
                patron += "*"
        
        # buscar palabras que coincidan
        if self.modo == "palabra":
            todas = self.gestor.todas_las_palabras()
        else:
            todas = self.gestor.todas_las_frases()
        
        coincidencias = []
        for palabra in todas:
            if len(palabra) == len(patron):
                coincide = True
                for i in range(len(palabra)):
                    if patron[i] != "*" and patron[i] != " " and patron[i] != palabra[i]:
                        coincide = False
                        break
                if coincide:
                    coincidencias.append(palabra)
        
        # contar letras en las coincidencias
        conteo = {}
        letras_usadas = self.letras_adivinadas.union(self.letras_falladas)
        
        for palabra in coincidencias:
            for letra in set(palabra):  # solo letras unicas por palabra
                if letra not in letras_usadas and letra != " ":
                    if letra in conteo:
                        conteo[letra] += 1
                    else:
                        conteo[letra] = 1
        
        # letra que mas aparece
        mejor_letra = None
        maximo = 0
        for letra, cantidad in conteo.items():
            if cantidad > maximo:
                maximo = cantidad
                mejor_letra = letra
        
        self.pistas_usadas += 1
    
        return {'exito': True, 'msj': f"Analizamiento completado...  Letra mas probable...¡{mejor_letra}!", 'letra': mejor_letra,
                'pistas_restantes': self.max_pistas - self.pistas_usadas}                                                                                                                    

    def finalizar_partida(self):
        #tiempo final
        self.tiempo_final = time.time()
        tiempo_total = self.tiempo_final - self.tiempo_inicio
        #Puntuación final
        self.calcular_puntuacion()
        # Actualizar estadísticas finales
        self.estadisticas['tiempo_total'] = tiempo_total 
        # Guardar estadísticas usando función la funcion de Tana
        self.gestor.guardar_stats(jugador=self.jugador, tiempo=round(tiempo_total, 2),
            intentos=self.intentos, victoria=self.victoria(),modo= self.modo)  
        # Retornar resumen completo de la partida
        resumen = { 'jugador': self.jugador, 'palabra': self.palabra_secreta,'resultado': 'VICTORIA' if self.victoria() else 'DERROTA',
            'puntuacion_final': self.puntuacion, }
        resumen['modo'] = self.modo
        resumen['dificultad'] = self.dificultad
        resumen['categoria'] = self.categoria
        # datos de tiempo e intentos
        resumen['tiempo_total_segundos'] = round(tiempo_total, 2)
        resumen['intentos_fallidos'] = self.intentos
        resumen['pistas_usadas'] = self.pistas_usadas
        # porcentajes y stats
        resumen['porcentaje_aciertos'] = self.estadisticas['porcentaje_aciertos']
        resumen['porcentaje_palabra_adivinada'] = self.porcentaje_adivinado()
        # estadisticas adicionales
        resumen['estadisticas_detalladas'] = self.stat_completo()
        resumen['multiplicador_aplicado'] = self.mult_dificultad.get(self.dificultad, 1.0)
        resumen['etapa_final'] = self.etapa_ahorcado()
        return resumen
