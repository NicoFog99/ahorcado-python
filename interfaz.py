#Interfaz Kapil Kumar

import os                                      #para limpiar la pantalla.
from gestor_palabras import GestorPalabras     #clase para cargar palabras/frases, categoría y etadísticas.
from logica import LogicaJuego                 #carga la lógica y representa estado, comprueba letras, pistas, final de partida.


class InterfazConsola:                         #dibuja el ahorcado, pide datos (nombre, modo, dificultad, categoría)
                                               #muestra estado (progreso, intentos, puntuación) 
                                               #menú principal, bucle del juego y muestra estadísticas globales con el resumen final.
                        
    # === Dibujo modo palabra (6 intentos × 2 etapa = 12) ===
    def dibujar_ahorcado_palabra(self, etapa): #indica que dibujo mostrar.
        dibujos = [                            #lista de Strings.
            """
        
        
        
            ========""",
            """
               |
               |
               |
               |
               |
            ========""",
            """
               +----+
               |
               |
               |
               |
            ========""",
            """
               +----+
               |    |
               |
               |
               |
            ========""",
            """
               +----+
               |    |
               O
               |
               |
            ========""",
            """
               +----+
               |    |
               O
               |
               |
            ========""",
            """
               +----+
               |    |
               O
               |
              /
            ========""",
            """
               +----+
               |    |
               O
               |
              / \\
            ========""",
            """
               +----+
               |    |
               O
              /|
              / \\
            ========""",
            """
               +----+
               |    |
               O
              /|\\
              / \\
            ========""",
            """
               +----+
               |    |
              [O
              /|\\
              / \\
            ========""",
            """
               +----+
               |    |
              [O]
              /|\\
              / \\
            ========"""
    ]

        print(dibujos[min(etapa, len(dibujos) - 1)])  #evita que se rompa si etapa es demasiado grande por índice fuera de rango.

    # === Dibujo modo frase (12 intentos × 1 etapa = 12) nuevo para modo frase ===
    def dibujar_ahorcado_frase(self, etapa):
        dibujos = [
            """
        
        
        
            ========""",
            """
               |
               |
               |
               |
               |
            ========""",
            """
               +----+
               |
               |
               |
               |
            ========""",
            """
               +----+
               |    |
               |
               |
               |
            ========""",
            """
               +----+
               |    |
               O    |
               |    |
               |
            ========""",
            """
               +----+
               |    |
               O    |
              /|    |
               |
            ========""",
            """
               +----+
               |    |
               O    |
              /|\\   |
               |
            ========""",
            """
               +----+
               |    |
               O    |
              /|\\   |
              /     |
            ========""",
            """
               +----+
               |    |
               O    |
              /|\\   |
              / \\   |
            ========""",
            """
               +----+
               |    |
              [O    |
              /|\\   |
              / \\   |
            ========""",
            """
               +----+
               |    |
              [O]   |
              /|\\   |
              / \\   |
            ========""",
            """
               +----+
               |    |
              [O]   |
              /|\\   |
              / \\   |
            ========"""
        ]
        print(dibujos[min(etapa, len(dibujos) - 1)])   #evita que se rompa si etapa es demasiado grande por índice fuera de rango.

    #=== Selector de dibujo según el modo ===
    def dibujar_ahorcado(self, etapa, modo="palabra"): #selecciona el dibujo correcto según el modo.
        if modo == "palabra":                          # modo == "palabra".
            self.dibujar_ahorcado_palabra(etapa)
        else:                                          # modo == "frase".
            self.dibujar_ahorcado_frase(etapa)

    def __init__(self):                                #al crear la interfaz, crea un GestorPalabras (categría, palabras y estadísticas).
        self.gestor = GestorPalabras()

    def limpiar_pantalla(self):                        #limpia pantalla (para Windows y Linux/Mac).
        os.system('cls' if os.name == 'nt' else 'clear')

    def mostrar_titulo(self):                          #muestra título (cabecera).
        print("=" * 50)
        print("🪢  JUEGO DEL AHORCADO  🪢".center(50))
        print("=" * 50)

    def pedir_datos_iniciales(self):                   #pide datos iniciales, elimina espacios y si queda vacío asigna "jugador1".
        jugador = input("Nombre del jugador: ").strip() or "Jugador1"

        print("\n" + "=" * 30)                         #selección del MODO
        print("🎮  SELECCIÓN DE MODO  🎮")
        print("=" * 30)
        print("\nModos disponibles:")
        print("1. Ahorcado tradicional (6 intentos)")
        print("2. Ahorcado avanzado (12 intentos)")
        
        while True:                                    #Primero: bucle para la selección del modo y lo guarda.
            opcion_modo = input("\nElige modo (1/2): ").strip()
            if opcion_modo == "1":
                modo = "palabra"
                break
            elif opcion_modo == "2":
                modo = "frase"
                break
            print("❌ Opción no válida. Introduce 1 o 2.")
        

        print("\n" + "=" * 30)
        print("📊  SELECCIÓN DE DIFICULTAD  📊")
        print("=" * 30)
        print("\nDificultades disponibles:")
        print("1. Fácil")
        print("2. Difícil")
        
        while True:                                     #Segundo: bucle para la selección de diicultad.
            opcion_dif = input("Elige dificultad (1/2): ").strip()
            if opcion_dif == "1":
                dificultad = "facil"
                break
            elif opcion_dif == "2":
                dificultad = "dificil"
                break
            print("❌ Opción no válida. Introduce 1 o 2.")
        
        #Selección de categoría
        print("\n" + "=" * 30)                           
        print("📂  SELECCIÓN DE CATEGORÍA  📂")
        print("=" * 30)
        
        if modo == "frase":                             #si es modo frase llama a cargar_frases para cargar la estructura.
            self.gestor.cargar_frases()
            categorias_disponibles = list(self.gestor.frases.keys())
        else:                                           #si es modo palabra lo toma desde self.gestor.palabras.
            categorias_disponibles = list(self.gestor.palabras.keys())
                
        print("\nCategorías disponibles:")              
        for i, cat in enumerate(categorias_disponibles, 1):
            print(f"{i}. {cat}")
        
        while True:                                     #imprime la categoría numerada: opción numérica.
            try:
                opcion_cat = input(f"\nElige categoría (1-{len(categorias_disponibles)}): ").strip()
                opcion_num = int(opcion_cat)
                if 1 <= opcion_num <= len(categorias_disponibles):
                    categoria = categorias_disponibles[opcion_num-1]
                    break
                else:
                    print(f"❌ Número fuera de rango. Introduce 1-{len(categorias_disponibles)}.")

            except ValueError:                          #imprime la categoría numerada: escribiendo el nombre de ella.
                if opcion_cat.lower() in [cat.lower() for cat in categorias_disponibles]:
                    for cat in categorias_disponibles:  #busca el nombre exacto en minúsculas.
                        if cat.lower() == opcion_cat.lower():
                            categoria = cat
                            break
                    break
                print(f"❌ Opción no válida. Introduce un número (1-{len(categorias_disponibles)}) o el nombre de la categoría.")
        
        print("\n✅ Modo de juego seleccionado:")
        print(f"   Modo: {'PALABRA' if modo == 'palabra' else 'FRASE'}")
        print(f"   Dificultad: {'FÁCIL' if dificultad == 'facil' else 'DIFÍCIL'}")
        print(f"   Categoría: {categoria}")
        
        return jugador, categoria, dificultad, modo     #finalmente imprime todo.
    
    def mostrar_estado(self, estado):                   #recibe un diccionario (estado) que lo devuelve desde el archivo (lógica) y dibuja el muñeco por etapa.
        self.dibujar_ahorcado(estado['etapa_ahorcado'], estado.get('modo', 'palabra'))

        modo_str = "PALABRA" if estado.get('modo') == "palabra" else "FRASE"     #muestra informacion del modo.
        print(f"\n🎮 Modo: {modo_str}")
        
        palabra = estado['palabra_secreta']             
        letras = estado['letras_adivinadas']

        if palabra:                         #Sugiere que estado a veces podría venir enmascarada o vacía, pues lo imprime tal cual usando parabra_secreta.
            progreso = palabra
        else:
            
            if estado.get('modo') == "frase":                              #muestra espacios para el modo frase, recorre cada carácter de la frase,
                progreso = "".join(                                        #si la letra fue adivinada, la muestra, si no es letra, muestra tal cual,
                    char if char in letras or not char.isalpha() else "_"  #si es letra no adivinada, muestra _.
                    for char in self.juego.palabra_secreta                 
                )
                progreso = " ".join(progreso.split())                      #normaliza espacios entre palabras para mejorar la visualización

            else:
                progreso = " ".join(                                       #caso modo frase
                    char if char in letras else "_"                        #si la letra está, lo muestra sino está mueta _.
                    for char in self.juego.palabra_secreta
                )

        print("\nPalabra:", progreso)                                      #información que viene desde la lógica (letras, intento, pistas, puntuación y tiempo)
        print("Letras incorrectas:", " ".join(sorted(estado['letras_incorrectas'])))
        print(f"Intentos: {estado['intentos_fallidos']} / {estado['max_intentos']}")
        print(f"Pistas restantes: {estado['pistas_restantes']}")
        print(f"Puntuación: {estado['puntuacion_actual']}")
        print(f"Tiempo: {estado['tiempo_transcurrido']}s")

    def mostrar_menu(self):                                                #se imprime la información en el terminal.
        print("\nOpciones:")
        print("1️⃣  Intentar una letra")
        print("2️⃣  Pista letra")
        print("3️⃣  Sugerencia óptima")
        print("0️⃣  Salir")

    #===Muestra estadísticas globales ===
    def mostrar_estadisticas(self):
        """Muestra estadísticas globales"""
        stats = self.gestor.mostrar_estadisticas_globales()                #pide estadísticas leyendo desde stats.json.
        
        if stats:                                                          #si hay stats, lo imprime (total de partidas, vicorias, %, tiempo).
            print("\n" + "="*40)
            print("📊 ESTADÍSTICAS GLOBALES")
            print("="*40)
            print(f"Partidas jugadas: {stats['total']}")
            print(f"Victorias: {stats['victorias']}")
            print(f"Porcentaje victorias: {stats['porcentaje']}%")
            print(f"Promedio intentos: {stats['promedio']}")
            print(f"Récord tiempo: {stats['record']}s")
            print("="*40)
        else:                                                              #en caso contrario y presionamos enter.
            print("\n⚠️ No hay estadísticas")
        
        input("\nPresiona ENTER...")

    #===Menú principal===
    def ejecutar(self):                                                    #contiene dos bucles (el menú principal y de la partida).

        while True:
            self.limpiar_pantalla()
            self.mostrar_titulo()
            
            print("\n1️⃣  Jugar")
            print("2️⃣  Ver estadísticas")
            print("0️⃣  Salir")
            
            opcion_menu = input("\nOpción: ").strip()
            
            if opcion_menu == "0":                                          #sale del programa.
                print("¡Hasta luego!")
                break
            
            elif opcion_menu == "2":                                        #muestra estadísticas.
                self.mostrar_estadisticas()
                continue
            
            elif opcion_menu != "1":                                        #si no es "1", da error y vuelve.
                print("❌ Opción no válida")
                input("\nPresiona ENTER...")
                continue
            jugador, categoria, dificultad, modo = self.pedir_datos_iniciales()         #crea instancia de lo elegido.
            self.juego = LogicaJuego(self.gestor, categoria, dificultad, jugador, modo) #muestra: progreso, intento de letras, etc...

            while True:                                                     #en cada iteración pide a la lógica, lo pinta.
                self.limpiar_pantalla()
                self.mostrar_titulo()

                estado = self.juego.get_estado()
                self.mostrar_estado(estado)

                if estado['ganado'] or estado['perdido']:                   #si ya ganó o perdió, sale del bucle.
                    break

                self.mostrar_menu()
                opcion = input("\nElige una opción: ").strip()

                if opcion == "1":                                           
                    letra = input("Introduce una letra: ").strip().upper()  
                    
                    if len(letra) !=1:                                                      #debe tener longitud 1.
                        print("❌ Error: Introduce una sola letra")
                        input("\nPulsa ENTER para continuar...")
                        continue

                    if not letra.isalpha() or letra not in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ":   #debe ser alfabética español.
                        print("❌ Error: Solo se permiten letras del alfabeto español (A-Z, Ñ)")
                        input("\nPulsa ENTER para continuar...")
                        continue

                    ok, mensaje = self.juego.intentar_letra(letra)                  #devuelve si fue ok y un mensaje para mostrar.
                    print(mensaje)
                    input("\nPulsa ENTER para continuar...")


                elif opcion == "2":
                    res = self.juego.mostrar_pista_final()                          #opción 2, muestra pista desde el diccionario.
                    print(res['msj'])
                    input("\nPulsa ENTER para continuar...")

                elif opcion == "3":
                    res = self.juego.pista_inteligente()                            #opción 3, también devuelve desde el diccionario.
                    print(res['msj'])
                    input("\nPulsa ENTER para continuar...")

                elif opcion == "0":                                                 #opción 0, para salir del juego.
                    print("Saliendo del juego...")
                    break
                
            resumen = self.juego.finalizar_partida()                                #guarda la estadística, finaliza la partida y muestra el resumen.
            self.limpiar_pantalla()

                                    #===Imprimimos los datos===
            #===Encabezado===
            print("\n" + "=" * 60)
            print("🎯  RESULTADO FINAL  🎯".center(60))
            print("=" * 60)

            #===Información básica===
            print(f"\n👤 Jugador: {resumen['jugador']}")
            print(f"🎮 Modo: {resumen['modo'].upper()} | Dificultad: {resumen['dificultad'].upper()}")
            print(f"📂 Categoría: {resumen['categoria']}")
            print(f"💬 Palabra/Frase: {resumen['palabra']}")
            print(f"🏆 Resultado: {resumen['resultado']}")

            #===Estadísticas del rendimiento===
            print("\n" + "-" * 60)
            print("📊 ESTADÍSTICAS DE RENDIMIENTO")
            print("-" * 60)
            self.dibujar_ahorcado(resumen['etapa_final'], resumen['modo'])      #dibuja el ahorcado final.
            stats = resumen['estadisticas_detalladas']

            print(f"\n💯 PUNTUACIÓN:")
            print(f"   Puntuación final: {resumen['puntuacion_final']} puntos")
            print(f"   Multiplicador: x{resumen['multiplicador_aplicado']}")
            print(f"   Tiempo empleado: {resumen['tiempo_total_segundos']}s")

            print(f"\n🔤 PRECISIÓN DE LETRAS:")
            print(f"   Letras intentadas: {stats['total_letras_intentadas']}")
            print(f"   ├─ Aciertos: {stats['aciertos']} ✓")
            print(f"   ├─ Errores: {resumen['intentos_fallidos']} ✗")
            print(f"   ├─ Precisión: {resumen['porcentaje_aciertos']:.1f}%")
            print(f"   └─ Eficiencia: {stats['eficiencia']:.1f}%")

            print(f"\n💡 USO DE PISTAS:")
            print(f"   Total: {resumen['pistas_usadas']}/3")
            print(f"   ├─ Pistas vocales: {stats['pistas_vocales_usadas']}")
            print(f"   └─ Pistas consonantes: {stats['pistas_consonantes_usadas']}")

            print(f"\n📈 PROGRESO:")
            print(f"   Palabra completada: {resumen['porcentaje_palabra_adivinada']:.1f}%")
            print(f"   Letras únicas encontradas: {len(self.juego.letras_adivinadas)}/{stats['letras_unicas']}")
            print(f"   Etapa final del ahorcado: {resumen['etapa_final']}/11")

            print("\n" + "=" * 60)
            print("✅ Estadísticas guardadas en stats.json")
            print("=" * 60)

            input("\nPresiona ENTER para volver al menú...")                #finalmente presiona enter para regresar.

#===Punto de entrada===
if __name__ == "__main__":                                                  #se crea la interfaz y arranca el menú 
    InterfazConsola().ejecutar()