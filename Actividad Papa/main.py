import tkinter as tk
from tkinter import messagebox
import random

# Definición exacta del tablero con TODOS los versículos bíblicos
TABLERO = [
    {"nombre": "Salida y Meta", "corto": "META / SALIDA", "tipo": "inicio"},
    {"nombre": "Jueces", "corto": "Jueces", "tipo": "pregunta", "pregunta": "¿Cual fue la mujer que acogió a su enemigo y después lo mato?", "respuesta": "Jael, Jueces 4:18-21"},
    {"nombre": "Genesis 1", "corto": "Genesis 1", "tipo": "pregunta", "pregunta": "¿Cuál fue el nombre que le dio Jacob al lugar donde lucho contra Dios?", "respuesta": "Peniel, Genesis 32:30"},
    {"nombre": "¿? 1", "corto": "¿? 1", "tipo": "pregunta", "pregunta": "Dentro de mi barriga luchaban los dos Gemelos, que con el tiempo se convertirían en dos naciones, ¿Quién soy?", "respuesta": "Rebeca, Genesis 25:20-23"},
    {"nombre": "Jonás", "corto": "Jonás", "tipo": "pregunta", "pregunta": "¿Cuál es el libro de la Biblia que termina con un signo de interrogación?", "respuesta": "Jonás 4:11"},
    {"nombre": "Genesis 2", "corto": "Genesis 2", "tipo": "pregunta", "pregunta": "Cual fue el nombre que le dio Jacob al lugar que soñó con Dios", "respuesta": "Bethel, Genesis 28:18-19"},
    {"nombre": "¿? 2", "corto": "¿? 2", "tipo": "pregunta", "pregunta": "Fui el primer rey de Israel, de la tribu de Benjamín. Comencé bien, pero mi fin fue trágico: ¿Quién soy?", "respuesta": "Saul, 1 Samuel 9:1-2 y 31:4"},
    {"nombre": "Mateo", "corto": "Mateo", "tipo": "pregunta", "pregunta": "De que se alimentaba Juan el Bautista:", "respuesta": "De langostas y miel, Mateo 3:4"},
    {"nombre": "Lucas 1", "corto": "Lucas 1", "tipo": "pregunta", "pregunta": "Cuantos discípulos envió Jesús de dos en dos para preparar los lugares a donde él pensaba ir", "respuesta": "70 discípulos. Lucas 10:1"},
    {"nombre": "Adelantar 5 Casillas", "corto": "AVANZA +5", "tipo": "accion", "movimiento": 5},
    {"nombre": "¿? 3", "corto": "¿? 3", "tipo": "pregunta", "pregunta": "Mis hermanos me odiaban, y me vendieron, pero llegue a ser Gobernador de Egipto, ¿Quién soy?", "respuesta": "José, Génesis 37:28 y 41:41"},
    {"nombre": "Genesis 3", "corto": "Genesis 3", "tipo": "pregunta", "pregunta": "Cuantos años vivió Adán:", "respuesta": "930 años Genesis 5:5"},
    {"nombre": "Isaías", "corto": "Isaías", "tipo": "pregunta", "pregunta": "A quien Dios le prolongo la vida por quince años", "respuesta": "Ezequías. Isaías 38:5"},
    {"nombre": "¿? 4", "corto": "¿? 4", "tipo": "pregunta", "pregunta": "Era Pastor, derrote a un Gigante con una piedra y fui Rey, ¿Quién soy?", "respuesta": "David, 1 Samuel 17:50"},
    {"nombre": "Lucas 2", "corto": "Lucas 2", "tipo": "pregunta", "pregunta": "¿Quién era un hombre rico y recaudador de impuesto?", "respuesta": "Saqueo, Lucas 19:2"},
    {"nombre": "Apocalipsis", "corto": "Apocalipsis", "tipo": "pregunta", "pregunta": "¿Cuál es el nombre de la isla donde Juan escribió el libro del apocalipsis?", "respuesta": "Isla de Patmos, Apocalipsis 1:9"},
    {"nombre": "¿? 5", "corto": "¿? 5", "tipo": "pregunta", "pregunta": "Soy el hombre que más años vivió según la Biblia, 969 años, ¿Quién soy?", "respuesta": "Matusalén, Génesis 5:27"},
    {"nombre": "Genesis 4", "corto": "Genesis 4", "tipo": "pregunta", "pregunta": "Que le dio el faraón a José cuando lo nombro Gobernador", "respuesta": "El anillo oficial, Genesis 41:42"},
    {"nombre": "Hechos", "corto": "Hechos", "tipo": "pregunta", "pregunta": "Cual fue el día en el que descendió el espíritu santo", "respuesta": "Día de pentecostés, Hechos 2:1-4"},
    {"nombre": "Perdiste el Juego", "corto": "ELIMINADO", "tipo": "eliminacion"},
    {"nombre": "¿? 6", "corto": "¿? 6", "tipo": "pregunta", "pregunta": "Construí un barco enorme sin tener el mar cerca: ¿Quién soy?", "respuesta": "Noé, Génesis 6:14 y 22"},
    {"nombre": "Lucas 3", "corto": "Lucas 3", "tipo": "pregunta", "pregunta": "Quien salto de alegría en el vientre de su madre al escuchar el saludo de María", "respuesta": "Juan el Bautista, Lucas 1:44"},
    {"nombre": "Genesis 5", "corto": "Genesis 5", "tipo": "pregunta", "pregunta": "Durante cual día de la creación creo Dios el Sol, la luna y las estrellas", "respuesta": "4to día, Genesis 1:14-19"},
    {"nombre": "Juan", "corto": "Juan", "tipo": "pregunta", "pregunta": "Que discípulo acompaño a Jesús hasta su crucifixión", "respuesta": "Juan, Juan 19:26-27"},
    {"nombre": "Timoteo", "corto": "Timoteo", "tipo": "pregunta", "pregunta": "Como se llamaba la mama y la abuela de Timoteo", "respuesta": "Eunice y Loida, 2da de Timoteo 1:5"},
    {"nombre": "¿? 7", "corto": "¿? 7", "tipo": "pregunta", "pregunta": "Soy el material que Dios me pidió usar para el arca, no soy metal ni plástico: ¿Que soy?", "respuesta": "Madera de gofer (brea), Génesis 6:14"},
    {"nombre": "Genesis 6", "corto": "Genesis 6", "tipo": "pregunta", "pregunta": "De quien era sobrino Lot:", "respuesta": "De Abrahán, Genesis 12:5"},
    {"nombre": "¿? 8", "corto": "¿? 8", "tipo": "pregunta", "pregunta": "Soy el ave que regreso trayendo una rama de olivo: ¿Quién soy?", "respuesta": "La paloma, Génesis 8:11"},
    {"nombre": "Retroceder 10 casillas", "corto": "RETRO -10", "tipo": "accion", "movimiento": -10},
    {"nombre": "Lucas 4", "corto": "Lucas 4", "tipo": "pregunta", "pregunta": "Qué edad tenía Jesús al comenzar su ministerio:", "respuesta": "30 años, Lucas 3:23"},
    {"nombre": "¿? 9", "corto": "¿? 9", "tipo": "pregunta", "pregunta": "Soy la promesa colorida que Dios puso en el Cielo: ¿Que soy?", "respuesta": "El arcoíris, Génesis 9:13"},
    {"nombre": "Éxodo 1", "corto": "Éxodo 1", "tipo": "pregunta", "pregunta": "Cual fue el mar que se abrió para que pasara Moisés y el pueblo de Israel", "respuesta": "El mar rojo, Éxodo 15:4"},
    {"nombre": "Genesis 7", "corto": "Genesis 7", "tipo": "pregunta", "pregunta": "Que hombres no murieron según lo menciona la Biblia:", "respuesta": "ENOC, Genesis 5:24 y ELIAS 2da de reyes 2:11"},
    {"nombre": "¿? 10", "corto": "¿? 10", "tipo": "pregunta", "pregunta": "Soy la primera ave que salió del arca y no volvió: ¿Quién soy?", "respuesta": "El Cuervo, Génesis 8:7"},
    {"nombre": "Daniel", "corto": "Daniel", "tipo": "pregunta", "pregunta": "Cual fue el rey que hecho a Daniel en el foso de los Leones:", "respuesta": "Darío, Daniel Capitulo 6"},
    {"nombre": "Éxodo 2", "corto": "Éxodo 2", "tipo": "pregunta", "pregunta": "Como se llamaba la Esposa de Moisés", "respuesta": "Cefora, Éxodo 2:21"},
    {"nombre": "Proverbios / Eclesiastés", "corto": "Prov/Ecle", "tipo": "pregunta", "pregunta": "Quien escribió los libros de proverbios y Eclesiastés:", "respuesta": "Salomón, Proverbios 1:1 y Eclesiastés 1:1"},
    {"nombre": "Dios", "corto": "Dios", "tipo": "pregunta", "pregunta": "Cuáles son los dos libros de la Biblia que no mencionan explícitamente el nombre de Dios", "respuesta": "Esther y Cantar de los Cantares"}
]

COLORES_HEX = [
    "#E6194B", "#3CB44B", "#FFE119", "#4363D8", "#F58231",
    "#911EB4", "#46F0F0", "#F032E6", "#BCF60C", "#FABEBE",
    "#008080", "#E6BEFF", "#9A6324", "#FFFAC8", "#800000",
    "#AAFFC3", "#808000", "#FFD8B1", "#000075", "#808080"
]

class Jugador:
    def __init__(self, id_jugador, color):
        self.nombre = f"Jugador {id_jugador}"
        self.icono = "🧔"
        self.color = color
        self.posicion = 0
        self.activo = True

class MonopolyCristianoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Monopolio Cristiano")
        self.root.geometry("1100x700") 
        self.root.minsize(900, 600)    
        self.root.configure(bg="#f4f4f9")

        try:
            self.root.state('zoomed')
        except tk.TclError:
            self.root.attributes('-zoomed', True)

        self.is_fullscreen = False
        
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.manejar_escape)
        # Cambio: el espacio ahora evalúa si tira dados o cierra ficha
        self.root.bind("<space>", self.manejar_espacio)
        self.root.bind("<Return>", self.intentar_cerrar_ficha)

        self.tamano_celda = 50
        self.offset_x = 0
        self.offset_y = 0
        self.frame_ficha = None

        self.jugadores = []
        self.turno_actual = 0
        self.tiempo_restante = 15
        self.timer_id = None
        
        # Variables para Animación
        self.pasos_restantes = 0
        self.direccion = 1

        self.pantalla_inicio()

    def manejar_escape(self, event=None):
        if self.frame_ficha and self.frame_ficha.winfo_exists():
            self.intentar_cerrar_ficha(event)
        else:
            self.exit_fullscreen(event)

    def manejar_espacio(self, event=None):
        # Si la ficha emergente está abierta, intentamos cerrarla
        if self.frame_ficha and self.frame_ficha.winfo_exists():
            self.intentar_cerrar_ficha(event)
        # Si no hay ficha, evaluamos si el botón de dados está activo para tirar
        elif hasattr(self, 'btn_dados') and self.btn_dados.winfo_exists() and self.btn_dados['state'] == tk.NORMAL:
            self.tirar_dados()

    def intentar_cerrar_ficha(self, event=None):
        if self.frame_ficha and self.frame_ficha.winfo_exists():
            if self.btn_ficha_cerrar['state'] == tk.NORMAL:
                self.btn_ficha_cerrar.invoke()

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes("-fullscreen", self.is_fullscreen)

    def exit_fullscreen(self, event=None):
        self.is_fullscreen = False
        self.root.attributes("-fullscreen", False)

    def limpiar_ventana(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def obtener_coordenadas(self, indice):
        if indice == 0: return 9, 10
        elif 1 <= indice <= 8: return 9 - indice, 10
        elif indice == 9: return 0, 10
        elif 10 <= indice <= 18: return 0, 10 - (indice - 9)
        elif indice == 19: return 0, 0
        elif 20 <= indice <= 27: return indice - 19, 0
        elif indice == 28: return 9, 0
        elif 29 <= indice <= 37: return 9, indice - 28
        return 0, 0

    def pantalla_inicio(self):
        self.limpiar_ventana()
        frame = tk.Frame(self.root, bg="#f4f4f9")
        frame.pack(expand=True)

        tk.Label(frame, text="🎲 Monopolio Cristiano 🎲", font=("Helvetica", 48, "bold"), bg="#f4f4f9").pack(pady=30)
        tk.Label(frame, text="¿Cuántos van a participar? (2 - 20):", font=("Helvetica", 24), bg="#f4f4f9").pack(pady=15)

        self.entry_jugadores = tk.Entry(frame, font=("Helvetica", 24), width=5, justify="center")
        self.entry_jugadores.pack(pady=15)
        self.entry_jugadores.insert(0, "2")

        tk.Button(frame, text="Comenzar Juego", font=("Helvetica", 24, "bold"), bg="#4CAF50", fg="white", 
                  command=self.iniciar_juego, padx=40, pady=20).pack(pady=40)
                  
        tk.Label(frame, text="Pulsa F11 en cualquier momento para Pantalla Completa", font=("Helvetica", 14, "italic"), fg="gray", bg="#f4f4f9").pack(pady=10)

    def iniciar_juego(self):
        try:
            num = int(self.entry_jugadores.get())
            if 2 <= num <= 20:
                self.jugadores = [Jugador(i+1, COLORES_HEX[i]) for i in range(num)]
                
                # Reiniciar el estado de TODAS las preguntas al empezar nueva partida
                for casilla in TABLERO:
                    if casilla["tipo"] == "pregunta":
                        casilla["respondida"] = False
                        
                self.pantalla_juego()
            else:
                messagebox.showerror("Error", "Por favor ingresa un número entre 2 y 20.")
        except ValueError:
            messagebox.showerror("Error", "Entrada inválida. Ingresa un número.")

    def pantalla_juego(self):
        self.limpiar_ventana()
        
        self.frame_tablero = tk.Frame(self.root, bg="white", bd=2, relief=tk.SUNKEN)
        self.frame_tablero.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=20)

        self.canvas = tk.Canvas(self.frame_tablero, bg="#E8F5E9", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", self.redimensionar_tablero)

        self.frame_controles = tk.Frame(self.root, bg="#f4f4f9", width=400)
        self.frame_controles.pack(side=tk.RIGHT, fill=tk.Y, expand=False, padx=20, pady=20)
        self.frame_controles.pack_propagate(False)

        tk.Label(self.frame_controles, text="📖 MONOPOLIO", font=("Helvetica", 24, "bold"), fg="#2E7D32", bg="#f4f4f9").pack(pady=20)
        tk.Frame(self.frame_controles, height=2, bg="#CCC", width=300).pack(pady=10)

        self.lbl_turno = tk.Label(self.frame_controles, text="", font=("Helvetica", 32, "bold"), bg="#f4f4f9")
        self.lbl_turno.pack(pady=20)

        self.lbl_posicion = tk.Label(self.frame_controles, text="", font=("Helvetica", 18), bg="#f4f4f9")
        self.lbl_posicion.pack(pady=10)

        self.btn_dados = tk.Button(self.frame_controles, text="🎲 Tirar Dados (Espacio)", font=("Helvetica", 22, "bold"), 
                                   bg="#2196F3", fg="white", command=self.tirar_dados, padx=20, pady=20)
        self.btn_dados.pack(pady=40)

        self.lbl_resultado_dados = tk.Label(self.frame_controles, text="", font=("Helvetica", 20, "italic"), bg="#f4f4f9")
        self.lbl_resultado_dados.pack(pady=10)

        self.actualizar_interfaz_turno()

    def redimensionar_tablero(self, event):
        ancho = event.width
        alto = event.height
        
        self.tamano_celda = min(ancho // 10, alto // 11)
        self.offset_x = (ancho - (10 * self.tamano_celda)) // 2
        self.offset_y = (alto - (11 * self.tamano_celda)) // 2
        
        self.dibujar_tablero_estatico()

    def dibujar_tablero_estatico(self):
        self.canvas.delete("all")
        for i, casilla in enumerate(TABLERO):
            x, y = self.obtener_coordenadas(i)
            px = self.offset_x + (x * self.tamano_celda)
            py = self.offset_y + (y * self.tamano_celda)

            color_fondo = "white"
            if casilla["tipo"] == "inicio": color_fondo = "#81C784"
            elif casilla["tipo"] == "accion": color_fondo = "#FFF176"
            elif casilla["tipo"] == "eliminacion": color_fondo = "#E57373"

            self.canvas.create_rectangle(px, py, px+self.tamano_celda, py+self.tamano_celda, fill=color_fondo, outline="black")
            
            tam_fuente = max(7, int(self.tamano_celda * 0.12))
            self.canvas.create_text(px + self.tamano_celda/2, py + self.tamano_celda*0.3, text=casilla["corto"], 
                                    font=("Helvetica", tam_fuente, "bold"), justify=tk.CENTER, width=self.tamano_celda-4)

        self.dibujar_fichas()

    def dibujar_fichas(self):
        self.canvas.delete("ficha")
        posiciones_ocupadas = {}
        radio = max(4, int(self.tamano_celda * 0.08))

        for jugador in self.jugadores:
            if not jugador.activo: continue
            
            pos_dibujo = jugador.posicion % 38
            idx_en_celda = posiciones_ocupadas.get(pos_dibujo, 0)
            
            cx, cy = self.obtener_coordenadas(pos_dibujo)
            px = self.offset_x + (cx * self.tamano_celda)
            py = self.offset_y + (cy * self.tamano_celda)

            columna_ficha = idx_en_celda % 4
            fila_ficha = idx_en_celda // 4

            espacio = radio * 2.5
            offset_x = (self.tamano_celda * 0.1) + columna_ficha * espacio
            offset_y = (self.tamano_celda * 0.5) + fila_ficha * espacio

            self.canvas.create_oval(px + offset_x, py + offset_y, 
                                    px + offset_x + (radio*2), py + offset_y + (radio*2), 
                                    fill=jugador.color, outline="black", tags="ficha")
            
            posiciones_ocupadas[pos_dibujo] = idx_en_celda + 1

    def actualizar_interfaz_turno(self):
        jugador = self.jugadores[self.turno_actual]
        self.lbl_turno.config(text=f"Turno:\n{jugador.nombre} {jugador.icono}", fg=jugador.color)
        
        casilla_actual = TABLERO[jugador.posicion % 38]['nombre']
        self.lbl_posicion.config(text=f"Casilla: {casilla_actual}")
        
        self.btn_dados.config(state=tk.NORMAL)
        self.lbl_resultado_dados.config(text="")
        self.dibujar_fichas()

    def tirar_dados(self):
        if self.btn_dados['state'] == tk.DISABLED: return
        self.btn_dados.config(state=tk.DISABLED)
        
        jugador = self.jugadores[self.turno_actual]
        # Casilla Imposible: La casilla 37 es "Dios" (índice 37).
        # Si está en la 37, tirar 2 dados haría que rebotara infinitamente.
        un_dado = (jugador.posicion == 37)
        
        self.animar_dados(10, un_dado)

    def animar_dados(self, iteraciones, un_dado):
        if iteraciones > 0:
            if un_dado:
                d1 = random.randint(1, 6)
                self.lbl_resultado_dados.config(text=f"🎲 Girando 1 dado: {d1}...")
            else:
                d1, d2 = random.randint(1, 6), random.randint(1, 6)
                self.lbl_resultado_dados.config(text=f"🎲 Girando: {d1} y {d2}...")
                
            self.root.after(100, lambda: self.animar_dados(iteraciones - 1, un_dado))
        else:
            if un_dado:
                d1_final = random.randint(1, 6)
                total = d1_final
                self.lbl_resultado_dados.config(text=f"🎲 ¡Salió un {d1_final}! (Mueve {total})")
            else:
                d1_final = random.randint(1, 6)
                d2_final = random.randint(1, 6)
                total = d1_final + d2_final
                self.lbl_resultado_dados.config(text=f"🎲 ¡Salió {d1_final} y {d2_final}! (Mueve {total})")
            
            jugador = self.jugadores[self.turno_actual]
            self.posicion_inicial = jugador.posicion
            self.pasos_restantes = total
            self.direccion = 1
            
            # Verificamos si se va a pasar de la Meta antes de empezar a moverse
            if self.posicion_inicial + total > 38:
                self.se_paso = True
            else:
                self.se_paso = False
                
            self.animar_movimiento()

    def animar_movimiento(self):
        jugador = self.jugadores[self.turno_actual]

        if self.pasos_restantes > 0:
            # Lógica de Rebote Exacto
            if getattr(self, 'se_paso', False) and jugador.posicion == 38:
                self.direccion = -1
                self.pasos_restantes = 38 - self.posicion_inicial
                
            jugador.posicion += self.direccion
            
            idx_dibujo = jugador.posicion % 38
            self.lbl_posicion.config(text=f"Moviendo... ({TABLERO[idx_dibujo]['corto']})")
            self.dibujar_fichas()

            self.pasos_restantes -= 1
            self.root.after(250, self.animar_movimiento)
        else:
            if getattr(self, 'se_paso', False):
                self.se_paso = False
                self.mostrar_ficha_se_paso()
            else:
                self.evaluar_casilla_final()

    def evaluar_casilla_final(self):
        jugador = self.jugadores[self.turno_actual]
        
        if jugador.posicion == 38:
            messagebox.showinfo("¡TENEMOS UN GANADOR!", f"🎉 ¡{jugador.nombre} {jugador.icono} ha caído exactamente en la Meta y GANA EL JUEGO! 🎉")
            self.pantalla_inicio()
            return
            
        casilla = TABLERO[jugador.posicion % 38]
        self.lbl_posicion.config(text=f"Cae en: {casilla['nombre']}")
        
        if casilla["tipo"] == "pregunta":
            if casilla.get("respondida", False):
                self.mostrar_ficha_respondida(casilla)
            else:
                casilla["respondida"] = True
                self.mostrar_ficha_grande(casilla)
        else:
            self.mostrar_ficha_grande(casilla)

    def mostrar_ficha_grande(self, casilla):
        self.frame_ficha = tk.Frame(self.root, bg="#FFFDE7", bd=10, relief=tk.RIDGE)
        self.frame_ficha.place(relx=0.5, rely=0.5, relwidth=0.85, relheight=0.85, anchor=tk.CENTER)

        inner_frame = tk.Frame(self.frame_ficha, bg="#FFFDE7")
        inner_frame.pack(expand=True, fill=tk.BOTH, padx=30, pady=30)

        self.lbl_ficha_tipo = tk.Label(inner_frame, text="", font=("Helvetica", 24, "bold"), bg="#FFFDE7")
        self.lbl_ficha_tipo.pack(pady=(0, 10))

        self.lbl_ficha_texto = tk.Label(inner_frame, text="", font=("Helvetica", 36, "bold"), bg="#FFFDE7", wraplength=1000, justify=tk.CENTER)
        self.lbl_ficha_texto.pack(expand=True, fill=tk.BOTH, pady=10)

        self.lbl_ficha_timer = tk.Label(inner_frame, text="", font=("Helvetica", 60, "bold"), fg="#f44336", bg="#FFFDE7")
        self.lbl_ficha_timer.pack(pady=15)

        self.lbl_ficha_respuesta = tk.Label(inner_frame, text="", font=("Helvetica", 28, "bold"), fg="#4CAF50", bg="#FFFDE7", wraplength=1200, justify=tk.CENTER)
        self.lbl_ficha_respuesta.pack(pady=10)

        self.btn_ficha_cerrar = tk.Button(inner_frame, text="Siguiente ➡ (Espacio)", font=("Helvetica", 20, "bold"), bg="#2196F3", fg="white", state=tk.DISABLED, command=self.cerrar_ficha, padx=20, pady=10)
        self.btn_ficha_cerrar.pack(pady=(10, 0))

        if casilla["tipo"] == "pregunta":
            self.lbl_ficha_tipo.config(text="📖 PREGUNTA BÍBLICA", fg="#333333")
            self.lbl_ficha_texto.config(text=casilla['pregunta'])
            self.tiempo_restante = 15
            self.actualizar_timer_ficha(casilla['respuesta'])
            
        elif casilla["tipo"] == "accion":
            mov = casilla["movimiento"]
            self.lbl_ficha_tipo.config(text="⚡ CASILLA DE ACCIÓN", fg="#FF9800")
            txt = f"¡Avanzas {mov} casillas!" if mov > 0 else f"¡Retrocedes {abs(mov)} casillas!"
            self.lbl_ficha_texto.config(text=txt, font=("Helvetica", 48, "bold"))
            self.btn_ficha_cerrar.config(state=tk.NORMAL)
            
        elif casilla["tipo"] == "eliminacion":
            self.lbl_ficha_tipo.config(text="☠️ ELIMINADO", fg="red")
            self.lbl_ficha_texto.config(text="¡HAS CAÍDO EN 'PERDISTE EL JUEGO'!\nQuedas eliminado.", font=("Helvetica", 48, "bold"), fg="red")
            self.btn_ficha_cerrar.config(state=tk.NORMAL)
            
        elif casilla["tipo"] == "inicio":
            self.lbl_ficha_tipo.config(text="🏁 SALIDA / META", fg="#4CAF50")
            self.lbl_ficha_texto.config(text="¡Has pasado por la casilla de Salida!", font=("Helvetica", 48, "bold"))
            self.btn_ficha_cerrar.config(state=tk.NORMAL)

    def actualizar_timer_ficha(self, respuesta_correcta):
        if self.tiempo_restante > 0:
            self.lbl_ficha_timer.config(text=f"⏱️ {self.tiempo_restante}", font=("Helvetica", 60, "bold"))
            self.tiempo_restante -= 1
            self.timer_id = self.root.after(1000, lambda: self.actualizar_timer_ficha(respuesta_correcta))
        else:
            self.lbl_ficha_timer.config(text="¡TIEMPO AGOTADO!", font=("Helvetica", 36, "bold"))
            self.lbl_ficha_respuesta.config(text=f"✅ RESPUESTA: {respuesta_correcta}")
            self.btn_ficha_cerrar.config(state=tk.NORMAL)

    def cerrar_ficha(self):
        self.frame_ficha.destroy()
        
        jugador = self.jugadores[self.turno_actual]
        casilla = TABLERO[jugador.posicion % 38]
        
        if casilla["tipo"] == "accion":
            self.pasos_restantes = abs(casilla["movimiento"])
            self.direccion = 1 if casilla["movimiento"] > 0 else -1
            self.se_paso = False
            self.animar_movimiento() 
        elif casilla["tipo"] == "eliminacion":
            jugador.activo = False
            self.dibujar_fichas()
            self.siguiente_turno()
        else:
            self.siguiente_turno()

    # --- TARJETAS VISUALES ---
    
    def mostrar_ficha_respondida(self, casilla):
        self.frame_ficha = tk.Frame(self.root, bg="#E3F2FD", bd=10, relief=tk.RIDGE)
        self.frame_ficha.place(relx=0.5, rely=0.5, relwidth=0.85, relheight=0.85, anchor=tk.CENTER)

        inner_frame = tk.Frame(self.frame_ficha, bg="#E3F2FD")
        inner_frame.pack(expand=True, fill=tk.BOTH, padx=30, pady=30)

        tk.Label(inner_frame, text="🔒 CASILLA YA VISITADA", font=("Helvetica", 24, "bold"), bg="#E3F2FD", fg="#1976D2").pack(pady=(0, 10))
        tk.Label(inner_frame, text=f"Alguien ya respondió la pregunta de:\n{casilla['nombre']}", font=("Helvetica", 36, "bold"), bg="#E3F2FD", wraplength=1000, justify=tk.CENTER).pack(expand=True, fill=tk.BOTH, pady=10)
        tk.Label(inner_frame, text="Conservas tu posición de forma segura.", font=("Helvetica", 28, "bold"), fg="#388E3C", bg="#E3F2FD", wraplength=1200, justify=tk.CENTER).pack(pady=10)

        self.btn_ficha_cerrar = tk.Button(inner_frame, text="Siguiente Turno ➡ (Espacio)", font=("Helvetica", 20, "bold"), bg="#2196F3", fg="white", command=self.cerrar_ficha_simple, padx=20, pady=10)
        self.btn_ficha_cerrar.pack(pady=(10, 0))

    def mostrar_ficha_se_paso(self):
        self.frame_ficha = tk.Frame(self.root, bg="#FFEBEE", bd=10, relief=tk.RIDGE)
        self.frame_ficha.place(relx=0.5, rely=0.5, relwidth=0.85, relheight=0.85, anchor=tk.CENTER)

        inner_frame = tk.Frame(self.frame_ficha, bg="#FFEBEE")
        inner_frame.pack(expand=True, fill=tk.BOTH, padx=30, pady=30)

        tk.Label(inner_frame, text="🚧 ¡TE PASASTE!", font=("Helvetica", 36, "bold"), bg="#FFEBEE", fg="#D32F2F").pack(pady=(0, 10))
        tk.Label(inner_frame, text="Sacaste un número mayor al necesario para llegar a la Meta.", font=("Helvetica", 32, "bold"), bg="#FFEBEE", wraplength=1000, justify=tk.CENTER).pack(expand=True, fill=tk.BOTH, pady=10)
        tk.Label(inner_frame, text="Regresas a tu posición original sin repetir la pregunta.", font=("Helvetica", 28, "bold"), fg="#D32F2F", bg="#FFEBEE", wraplength=1200, justify=tk.CENTER).pack(pady=10)

        self.btn_ficha_cerrar = tk.Button(inner_frame, text="Siguiente Turno ➡ (Espacio)", font=("Helvetica", 20, "bold"), bg="#2196F3", fg="white", command=self.cerrar_ficha_simple, padx=20, pady=10)
        self.btn_ficha_cerrar.pack(pady=(10, 0))

    def cerrar_ficha_simple(self):
        if self.frame_ficha:
            self.frame_ficha.destroy()
        self.siguiente_turno()

    def siguiente_turno(self):
        activos = [j for j in self.jugadores if j.activo]
        if len(activos) == 1:
            messagebox.showinfo("¡Fin del Juego!", f"🎉 ¡Todos los demás perdieron!\nEL GANADOR ES {activos[0].nombre} {activos[0].icono}")
            self.pantalla_inicio()
            return
        elif len(activos) == 0:
            messagebox.showinfo("¡Fin del Juego!", "Todos han perdido. ¡Empate!")
            self.pantalla_inicio()
            return

        while True:
            self.turno_actual = (self.turno_actual + 1) % len(self.jugadores)
            if self.jugadores[self.turno_actual].activo:
                break
        
        self.actualizar_interfaz_turno()

if __name__ == "__main__":
    root = tk.Tk()
    app = MonopolyCristianoApp(root)
    root.mainloop()