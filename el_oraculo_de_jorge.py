#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                         EL ORÁCULO DE MIGUEL                                  ║
║                    Un juego de misterio y decisiones                          ║
║                                                                               ║
║  En las profundidades de una terminal antigua, reside Jorge...               ║
║  Un oráculo digital que conoce secretos que preferirías olvidar.              ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

import subprocess
import time
import random
import sys
import os
from typing import Optional, List, Tuple
from dataclasses import dataclass
from enum import Enum

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURACIÓN DE COLORES Y ESTILOS
# ═══════════════════════════════════════════════════════════════════════════════

class Color:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'

    # Colores principales
    ROJO = '\033[91m'
    VERDE = '\033[92m'
    AMARILLO = '\033[93m'
    AZUL = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    BLANCO = '\033[97m'
    NEGRO = '\033[30m'

    # Fondos
    BG_ROJO = '\033[41m'
    BG_VERDE = '\033[42m'
    BG_AMARILLO = '\033[43m'
    BG_AZUL = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_NEGRO = '\033[40m'

# ═══════════════════════════════════════════════════════════════════════════════
# ARTE ASCII
# ═══════════════════════════════════════════════════════════════════════════════

LOGO_ORACULO = f"""
{Color.MAGENTA}{Color.BOLD}
    ╔══════════════════════════════════════════════════════════════════════════╗
    ║                                                                          ║
    ║   ███████╗██╗          ██████╗ ██████╗  █████╗  ██████╗██╗   ██╗██╗      ║
    ║   ██╔════╝██║         ██╔═══██╗██╔══██╗██╔══██╗██╔════╝██║   ██║██║      ║
    ║   █████╗  ██║         ██║   ██║██████╔╝███████║██║     ██║   ██║██║      ║
    ║   ██╔══╝  ██║         ██║   ██║██╔══██╗██╔══██║██║     ██║   ██║██║      ║
    ║   ███████╗███████╗    ╚██████╔╝██║  ██║██║  ██║╚██████╗╚██████╔╝███████╗ ║
    ║   ╚══════╝╚══════╝     ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝ ║
    ║                                                                          ║
    ║                        ██████╗ ███████╗                                  ║
    ║                        ██╔══██╗██╔════╝                                  ║
    ║                        ██║  ██║█████╗                                    ║
    ║                        ██║  ██║██╔══╝                                    ║
    ║                        ██████╔╝███████╗                                  ║
    ║                        ╚═════╝ ╚══════╝                                  ║
    ║                                                                          ║
    ║        ███╗   ███╗██╗ ██████╗ ██╗   ██╗███████╗██╗                       ║
    ║        ████╗ ████║██║██╔════╝ ██║   ██║██╔════╝██║                       ║
    ║        ██╔████╔██║██║██║  ███╗██║   ██║█████╗  ██║                       ║
    ║        ██║╚██╔╝██║██║██║   ██║██║   ██║██╔══╝  ██║                       ║
    ║        ██║ ╚═╝ ██║██║╚██████╔╝╚██████╔╝███████╗███████╗                  ║
    ║        ╚═╝     ╚═╝╚═╝ ╚═════╝  ╚═════╝ ╚══════╝╚══════╝                  ║
    ║                                                                          ║
    ╚══════════════════════════════════════════════════════════════════════════╝
{Color.RESET}"""

ORACULO_ASCII = f"""
{Color.CYAN}
                            .------.
                           /        \\
                          |  O    O  |
                          |    __    |
                           \\  \\__/  /
                            '-.  .-'
                               ||
                            {Color.MAGENTA}╔══════╗{Color.CYAN}
                            {Color.MAGENTA}║MIGUEL║{Color.CYAN}
                            {Color.MAGENTA}╚══════╝{Color.CYAN}
                         .------+------.
                        /       |       \\
                       /        |        \\
                      /_________|_________\\
                      \\         |         /
                       \\   {Color.AMARILLO}* * * * *{Color.CYAN}   /
                        \\ {Color.AMARILLO}*  ORACULO  *{Color.CYAN}/
                         \\{Color.AMARILLO}* * * * * * *{Color.CYAN}/
                          '-----------'
{Color.RESET}"""

BOLA_MAGICA = [
    f"""
{Color.MAGENTA}
              .-------.
            .'         '.
           /   {Color.AMARILLO}*     *{Color.MAGENTA}   \\
          |  {Color.AMARILLO}*  ~~~  *{Color.MAGENTA}  |
          |   {Color.AMARILLO}* ? *{Color.MAGENTA}    |
           \\  {Color.AMARILLO}*     *{Color.MAGENTA}  /
            '.       .'
              '-----'
{Color.RESET}""",
    f"""
{Color.CYAN}
              .-------.
            .'  {Color.AMARILLO}~ ~ ~{Color.CYAN}  '.
           /  {Color.AMARILLO}~       ~{Color.CYAN}  \\
          | {Color.AMARILLO}~    ?    ~{Color.CYAN} |
          |  {Color.AMARILLO}~     ~{Color.MAGENTA}   |
           \\   {Color.AMARILLO}~ ~ ~{Color.CYAN}   /
            '.       .'
              '-----'
{Color.RESET}""",
    f"""
{Color.VERDE}
              .-------.
            .' {Color.BLANCO}* * * *{Color.VERDE} '.
           / {Color.BLANCO}*       *{Color.VERDE} \\
          |{Color.BLANCO}*   !!!   *{Color.VERDE}|
          | {Color.BLANCO}*       *{Color.VERDE} |
           \\ {Color.BLANCO}* * * *{Color.VERDE} /
            '.       .'
              '-----'
{Color.RESET}"""
]

PUERTA_MISTERIOSA = f"""
{Color.DIM}{Color.AZUL}
                    ┌─────────────────┐
                    │ ░░░░░░░░░░░░░░░ │
                    │ ░░░░░░░░░░░░░░░ │
                    │ ░░░░░┌───┐░░░░░ │
                    │ ░░░░░│ ? │░░░░░ │
                    │ ░░░░░└───┘░░░░░ │
                    │ ░░░░░░░░░░░░░░░ │
                    │ ░░░░░░░░░░░░░░░ │
                    │ ░░░░░░░░░░░░░░░ │
                    └─────────────────┘
{Color.RESET}"""

# ═══════════════════════════════════════════════════════════════════════════════
# SISTEMA DE VOZ (MIGUEL)
# ═══════════════════════════════════════════════════════════════════════════════

class VozJorge:
    """Sistema de voz usando el comando say de macOS con la voz de Jorge."""

    @staticmethod
    def hablar(texto: str, velocidad: int = 180, esperar: bool = True) -> None:
        """Hace que Jorge hable el texto dado."""
        try:
            comando = ['say', '-v', 'Jorge', '-r', str(velocidad), texto]
            if esperar:
                subprocess.run(comando, check=True)
            else:
                subprocess.Popen(comando)
        except subprocess.CalledProcessError:
            pass  # Silenciosamente ignorar si say no está disponible
        except FileNotFoundError:
            print(f"{Color.ROJO}[!] Comando 'say' no disponible{Color.RESET}")

    @staticmethod
    def susurrar(texto: str) -> None:
        """Susurro misterioso (más lento)."""
        VozJorge.hablar(texto, velocidad=120)

    @staticmethod
    def exclamar(texto: str) -> None:
        """Exclamación dramática (más rápido)."""
        VozJorge.hablar(texto, velocidad=220)

    @staticmethod
    def dramatico(texto: str) -> None:
        """Pausa dramática antes de hablar."""
        time.sleep(1)
        VozJorge.hablar(texto, velocidad=150)

# ═══════════════════════════════════════════════════════════════════════════════
# EFECTOS VISUALES
# ═══════════════════════════════════════════════════════════════════════════════

class EfectosVisuales:
    """Efectos visuales para la terminal."""

    @staticmethod
    def limpiar_pantalla() -> None:
        os.system('clear' if os.name != 'nt' else 'cls')

    @staticmethod
    def escribir_lento(texto: str, delay: float = 0.03, color: str = "") -> None:
        """Efecto de máquina de escribir."""
        for char in texto:
            print(f"{color}{char}{Color.RESET}", end='', flush=True)
            time.sleep(delay)
        print()

    @staticmethod
    def parpadear(texto: str, veces: int = 3, delay: float = 0.3) -> None:
        """Hace parpadear un texto."""
        for _ in range(veces):
            print(f"\r{Color.BOLD}{texto}{Color.RESET}", end='', flush=True)
            time.sleep(delay)
            print(f"\r{' ' * len(texto)}", end='', flush=True)
            time.sleep(delay)
        print(f"\r{Color.BOLD}{texto}{Color.RESET}")

    @staticmethod
    def barra_progreso(duracion: float = 3, mensaje: str = "Consultando al oráculo") -> None:
        """Muestra una barra de progreso mística."""
        chars = "░▒▓█"
        width = 30

        for i in range(width + 1):
            porcentaje = i / width
            lleno = int(porcentaje * width)
            barra = f"{Color.MAGENTA}{'█' * lleno}{'░' * (width - lleno)}{Color.RESET}"
            simbolo = random.choice(['✧', '✦', '★', '☆', '◇', '◆'])
            print(f"\r{Color.CYAN}{simbolo} {mensaje}... [{barra}] {int(porcentaje * 100)}%{Color.RESET}", end='', flush=True)
            time.sleep(duracion / width)
        print()

    @staticmethod
    def efecto_mistico() -> None:
        """Muestra un efecto místico animado."""
        simbolos = ['✧', '✦', '★', '☆', '◇', '◆', '○', '●', '◎', '◉']
        for _ in range(20):
            linea = ' '.join(random.choice(simbolos) for _ in range(15))
            color = random.choice([Color.MAGENTA, Color.CYAN, Color.AMARILLO])
            print(f"\r{color}{linea}{Color.RESET}", end='', flush=True)
            time.sleep(0.1)
        print("\r" + " " * 50)

    @staticmethod
    def mostrar_bola_animada() -> None:
        """Anima la bola mágica."""
        for _ in range(3):
            for bola in BOLA_MAGICA:
                EfectosVisuales.limpiar_pantalla()
                print(bola)
                time.sleep(0.4)

# ═══════════════════════════════════════════════════════════════════════════════
# SISTEMA DE JUEGO
# ═══════════════════════════════════════════════════════════════════════════════

@dataclass
class EstadoJugador:
    """Estado del jugador en el juego."""
    nombre: str = "Desconocido"
    karma: int = 50  # 0-100
    misterios_resueltos: int = 0
    decisiones: List[str] = None
    destino: str = "indefinido"

    def __post_init__(self):
        if self.decisiones is None:
            self.decisiones = []

class TipoEvento(Enum):
    PREGUNTA_MORAL = "moral"
    ACERTIJO = "acertijo"
    PROFECIA = "profecia"
    DILEMA = "dilema"
    REVELACION = "revelacion"

@dataclass
class Evento:
    """Un evento en el juego."""
    tipo: TipoEvento
    titulo: str
    descripcion: str
    opciones: List[Tuple[str, int, str]]  # (texto, cambio_karma, respuesta_miguel)
    voz_intro: str

class Oraculo:
    """El Oráculo de Jorge - Motor principal del juego."""

    def __init__(self):
        self.voz = VozJorge()
        self.efectos = EfectosVisuales()
        self.jugador = EstadoJugador()
        self.eventos_jugados = 0
        self._inicializar_eventos()

    def _inicializar_eventos(self) -> None:
        """Inicializa todos los eventos del juego."""
        self.eventos = [
            # Dilemas morales
            Evento(
                tipo=TipoEvento.DILEMA,
                titulo="El Secreto del Vecino",
                descripcion="Descubres que tu vecino, un hombre amable, esconde un oscuro secreto del pasado...",
                opciones=[
                    ("Denunciarlo a las autoridades", -10, "La justicia tiene muchas formas. Has elegido la ley de los hombres."),
                    ("Hablar con él primero", 15, "La comprensión precede a la sabiduría. Has elegido escuchar."),
                    ("Ignorar lo que viste", -5, "El silencio también es una decisión. Cargarás con este peso."),
                    ("Usar la información para beneficio propio", -25, "La codicia nubla el alma. Este camino es oscuro.")
                ],
                voz_intro="Un secreto se revela ante tus ojos. Pero, ¿qué harás con él?"
            ),
            Evento(
                tipo=TipoEvento.PREGUNTA_MORAL,
                titulo="La Mentira Piadosa",
                descripcion="Un amigo cercano te pregunta si su trabajo es bueno. Es terrible, pero lo necesita para un concurso importante.",
                opciones=[
                    ("Decir la verdad cruel", 5, "La verdad duele, pero sana. Has elegido el camino difícil."),
                    ("Mentir para protegerlo", -5, "El amor a veces viste de mentira. Pero las mentiras tienen patas cortas."),
                    ("Ofrecer ayuda para mejorarlo", 20, "La verdad con amor es medicina. Has elegido sabiamente."),
                    ("Evitar responder", -10, "El silencio cobarde no es neutral. Es abandono.")
                ],
                voz_intro="La verdad y el amor, ¿pueden coexistir?"
            ),
            Evento(
                tipo=TipoEvento.ACERTIJO,
                titulo="El Acertijo de las Tres Puertas",
                descripcion="Tres puertas ante ti: una de oro, una de plata, una de madera vieja. Detrás de una está la sabiduría.",
                opciones=[
                    ("La puerta de oro", -15, "El brillo exterior engaña. La codicia te cegó."),
                    ("La puerta de plata", 0, "Ni bueno ni malo. La mediocridad es segura, pero vacía."),
                    ("La puerta de madera vieja", 25, "La humildad esconde tesoros. La sabiduría no necesita adornos."),
                    ("Ninguna, dar la vuelta", 10, "A veces la mejor decisión es no decidir. Interesante...")
                ],
                voz_intro="Tres puertas, tres destinos. Solo una esconde la verdad."
            ),
            Evento(
                tipo=TipoEvento.PROFECIA,
                titulo="La Visión del Futuro",
                descripcion="El oráculo te muestra un fragmento de tu futuro: te ves solo, pero en paz. ¿Cómo reaccionas?",
                opciones=[
                    ("Aceptar el destino con serenidad", 20, "La aceptación es la forma más alta de sabiduría."),
                    ("Luchar contra el destino", 5, "El espíritu rebelde tiene su mérito. Pero el destino es paciente."),
                    ("Pedir cambiar la visión", -10, "No se puede negociar con el tiempo. La arrogancia tiene precio."),
                    ("Dudar de la visión", 0, "La duda es el inicio de la sabiduría... o de la locura.")
                ],
                voz_intro="El futuro se revela. Pero el futuro, ¿está escrito en piedra?"
            ),
            Evento(
                tipo=TipoEvento.DILEMA,
                titulo="El Tren Sin Frenos",
                descripcion="Un tren descontrolado. En una vía, cinco personas. En la otra, una. Tú controlas el cambio de vías.",
                opciones=[
                    ("Cambiar la vía (salvar a cinco)", 5, "Los números hablan, pero el peso de una vida no se mide en cantidad."),
                    ("No hacer nada (el destino decide)", -5, "La inacción también es acción. Has elegido que otros carguen tu culpa."),
                    ("Sacrificarte tú mismo", 30, "El sacrificio supremo. Pocos tienen ese coraje."),
                    ("Buscar otra solución desesperada", 15, "La creatividad en la crisis es virtud. Aunque el tiempo apremia.")
                ],
                voz_intro="El clásico dilema del tren. Pero aquí, tú eres real."
            ),
            Evento(
                tipo=TipoEvento.REVELACION,
                titulo="El Espejo del Alma",
                descripcion="El oráculo te muestra un espejo. En él, no ves tu reflejo, sino tu verdadero yo interior.",
                opciones=[
                    ("Mirar profundamente", 15, "Valiente. Pocos soportan verse sin máscaras."),
                    ("Apartar la mirada", -10, "El miedo a uno mismo es el más profundo de todos."),
                    ("Romper el espejo", -20, "La negación violenta no destruye la verdad. Solo la oculta."),
                    ("Sonreír al reflejo", 25, "La autoaceptación es el primer paso hacia la paz interior.")
                ],
                voz_intro="El espejo no miente. ¿Estás listo para verte?"
            ),
            Evento(
                tipo=TipoEvento.PREGUNTA_MORAL,
                titulo="El Precio del Éxito",
                descripcion="Se te ofrece éxito garantizado en tu carrera, pero a costa de nunca volver a ver a tu familia.",
                opciones=[
                    ("Aceptar el trato", -25, "El éxito sin amor es un trono vacío en un reino desolado."),
                    ("Rechazar inmediatamente", 20, "Has elegido el amor sobre el poder. Sabio."),
                    ("Negociar mejores términos", -5, "Con fuerzas oscuras no se negocia. Pero lo intentaste."),
                    ("Preguntar por qué ese precio", 10, "La curiosidad es buena. Cuestionar los términos muestra inteligencia.")
                ],
                voz_intro="El éxito tiene un precio. ¿Cuánto estás dispuesto a pagar?"
            ),
            Evento(
                tipo=TipoEvento.ACERTIJO,
                titulo="El Cofre del Tiempo",
                descripcion="Un cofre puede llevarte al pasado para corregir UN error, o al futuro para ver tu destino final.",
                opciones=[
                    ("Ir al pasado", -5, "El pasado es un país extranjero. No puedes vivir allí."),
                    ("Ir al futuro", -5, "Conocer el final arruina el viaje. Has robado tu propia sorpresa."),
                    ("Destruir el cofre", 15, "El presente es el único momento real. Has elegido la vida."),
                    ("Guardarlo para después", 5, "La postergación tiene sabiduría. O es cobardía. El tiempo lo dirá.")
                ],
                voz_intro="El tiempo es un río. ¿Nadarás contra corriente o a favor?"
            ),
        ]

    def inicio(self) -> None:
        """Inicia el juego."""
        self.efectos.limpiar_pantalla()
        print(LOGO_ORACULO)
        time.sleep(1)

        self.voz.dramatico("Bienvenido, viajero, al Oráculo de Jorge.")
        self.efectos.escribir_lento(
            "\n    ╔════════════════════════════════════════════════════════════════╗",
            color=Color.CYAN
        )
        self.efectos.escribir_lento(
            "    ║  Has encontrado un lugar entre mundos, donde las preguntas     ║",
            color=Color.CYAN
        )
        self.efectos.escribir_lento(
            "    ║  encuentran respuestas... aunque no siempre las que deseas.    ║",
            color=Color.CYAN
        )
        self.efectos.escribir_lento(
            "    ╚════════════════════════════════════════════════════════════════╝\n",
            color=Color.CYAN
        )

        time.sleep(0.5)
        self.voz.hablar("Antes de comenzar, dime... ¿cuál es tu nombre?")

        print(f"\n{Color.AMARILLO}✧ {Color.BOLD}¿Cuál es tu nombre, viajero?{Color.RESET}")
        nombre = input(f"{Color.VERDE}  ➤ {Color.RESET}").strip()

        if not nombre:
            nombre = "Alma Errante"
            self.voz.hablar("Ah, un alma sin nombre. Te llamaré Alma Errante.")
        else:
            self.jugador.nombre = nombre
            self.voz.hablar(f"Ah, {nombre}. Un nombre con peso. Interesante.")

        self.jugador.nombre = nombre
        print(f"\n{Color.MAGENTA}Jorge susurra: {Color.ITALIC}\"El destino de {nombre} comienza a escribirse...\"{Color.RESET}\n")
        time.sleep(2)

    def mostrar_estado(self) -> None:
        """Muestra el estado actual del jugador."""
        karma_visual = self._generar_barra_karma()
        print(f"""
{Color.CYAN}╔══════════════════════════════════════════════════════════════════════════════╗
║  {Color.BOLD}ESTADO DEL ALMA{Color.RESET}{Color.CYAN}                                                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Color.AMARILLO}Nombre:{Color.RESET} {self.jugador.nombre:<20} {Color.CYAN}║  {Color.AMARILLO}Misterios:{Color.RESET} {self.jugador.misterios_resueltos:<5} {Color.CYAN}              ║
║  {Color.AMARILLO}Karma:{Color.RESET}  {karma_visual} {Color.CYAN}                                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
{Color.RESET}""")

    def _generar_barra_karma(self) -> str:
        """Genera una barra visual del karma."""
        karma = self.jugador.karma
        if karma >= 80:
            color = Color.VERDE
            estado = "Iluminado"
        elif karma >= 60:
            color = Color.CYAN
            estado = "Noble"
        elif karma >= 40:
            color = Color.AMARILLO
            estado = "Neutral"
        elif karma >= 20:
            color = Color.MAGENTA
            estado = "Sombrío"
        else:
            color = Color.ROJO
            estado = "Oscuro"

        lleno = int(karma / 5)
        barra = f"{color}{'█' * lleno}{'░' * (20 - lleno)}{Color.RESET}"
        return f"{barra} {karma}% ({estado})"

    def ejecutar_evento(self, evento: Evento) -> None:
        """Ejecuta un evento del juego."""
        self.efectos.limpiar_pantalla()
        print(ORACULO_ASCII)

        # Título del evento
        print(f"\n{Color.MAGENTA}{'═' * 60}{Color.RESET}")
        print(f"{Color.BOLD}{Color.AMARILLO}  ✧ {evento.titulo.upper()} ✧{Color.RESET}")
        print(f"{Color.MAGENTA}{'═' * 60}{Color.RESET}\n")

        # Jorge introduce el evento
        self.voz.hablar(evento.voz_intro)

        # Descripción con efecto
        self.efectos.escribir_lento(f"  {evento.descripcion}", delay=0.02, color=Color.BLANCO)
        print()

        # Mostrar opciones
        print(f"\n{Color.CYAN}  ¿Qué decides hacer?{Color.RESET}\n")
        for i, (opcion, _, _) in enumerate(evento.opciones, 1):
            print(f"  {Color.AMARILLO}[{i}]{Color.RESET} {opcion}")

        print(f"\n  {Color.DIM}[0] Consultar tu karma actual{Color.RESET}")

        # Obtener decisión
        while True:
            try:
                eleccion = input(f"\n{Color.VERDE}  ➤ Tu elección: {Color.RESET}").strip()

                if eleccion == '0':
                    self.mostrar_estado()
                    continue

                eleccion = int(eleccion)
                if 1 <= eleccion <= len(evento.opciones):
                    break
                print(f"{Color.ROJO}  Elige un número válido.{Color.RESET}")
            except ValueError:
                print(f"{Color.ROJO}  Por favor, ingresa un número.{Color.RESET}")

        # Procesar decisión
        opcion_elegida, cambio_karma, respuesta = evento.opciones[eleccion - 1]

        # Efecto dramático
        self.efectos.barra_progreso(2, "El oráculo medita tu decisión")
        self.efectos.mostrar_bola_animada()

        # Respuesta de Jorge
        self.efectos.limpiar_pantalla()
        print(f"\n{Color.MAGENTA}{'═' * 60}{Color.RESET}")
        print(f"{Color.BOLD}  EL ORÁCULO HABLA...{Color.RESET}")
        print(f"{Color.MAGENTA}{'═' * 60}{Color.RESET}\n")

        self.voz.dramatico(respuesta)
        self.efectos.escribir_lento(f"\n  \"{respuesta}\"", delay=0.04, color=Color.CYAN)

        # Actualizar karma
        self.jugador.karma = max(0, min(100, self.jugador.karma + cambio_karma))
        self.jugador.decisiones.append(opcion_elegida)
        self.jugador.misterios_resueltos += 1

        # Mostrar cambio de karma
        if cambio_karma > 0:
            print(f"\n  {Color.VERDE}✧ Tu karma aumenta (+{cambio_karma}){Color.RESET}")
            self.voz.hablar("Tu luz interior crece.", velocidad=200)
        elif cambio_karma < 0:
            print(f"\n  {Color.ROJO}✧ Tu karma disminuye ({cambio_karma}){Color.RESET}")
            self.voz.hablar("Sombras acechan tu alma.", velocidad=200)
        else:
            print(f"\n  {Color.AMARILLO}✧ Tu karma permanece igual{Color.RESET}")

        time.sleep(2)

    def final_del_juego(self) -> None:
        """Muestra el final del juego."""
        self.efectos.limpiar_pantalla()

        karma = self.jugador.karma

        # Determinar destino
        if karma >= 80:
            destino = "EL ILUMINADO"
            descripcion = "Has caminado el sendero de la luz. Tu alma brilla con sabiduría ancestral."
            color = Color.VERDE
            ascii_final = f"""
{Color.VERDE}
                    ★
                   /|\\
                  / | \\
                 /  |  \\
                /   ●   \\
               /____|____\\
                   / \\
                  /   \\
                 /     \\
{Color.RESET}"""
        elif karma >= 60:
            destino = "EL SABIO NOBLE"
            descripcion = "Tus decisiones reflejan un corazón noble. El equilibrio te favorece."
            color = Color.CYAN
            ascii_final = f"""
{Color.CYAN}
                   ◆◆◆
                  ◆   ◆
                 ◆  ●  ◆
                ◆   |   ◆
               ◆____|____◆
                   / \\
                  /   \\
{Color.RESET}"""
        elif karma >= 40:
            destino = "EL CAMINANTE"
            descripcion = "Ni luz ni sombra dominan tu camino. Eres un misterio incluso para ti mismo."
            color = Color.AMARILLO
            ascii_final = f"""
{Color.AMARILLO}
                  ░░░░░
                 ░░   ░░
                ░░  ?  ░░
               ░░   |   ░░
              ░░____|____░░
                   / \\
{Color.RESET}"""
        elif karma >= 20:
            destino = "EL SOMBRÍO"
            descripcion = "Las sombras te acompañan. No todo está perdido, pero el camino es difícil."
            color = Color.MAGENTA
            ascii_final = f"""
{Color.MAGENTA}
                  ▓▓▓▓▓
                 ▓▓   ▓▓
                ▓▓  ◈  ▓▓
               ▓▓   |   ▓▓
              ▓▓____|____▓▓
                   / \\
{Color.RESET}"""
        else:
            destino = "EL PERDIDO"
            descripcion = "La oscuridad te ha reclamado. Pero incluso en la noche más oscura, hay estrellas."
            color = Color.ROJO
            ascii_final = f"""
{Color.ROJO}
                  █████
                 ██   ██
                ██  ✖  ██
               ██   |   ██
              ██____|____██
                   / \\
{Color.RESET}"""

        self.jugador.destino = destino

        # Mostrar final
        print(ascii_final)
        print(f"\n{color}{'═' * 60}{Color.RESET}")
        print(f"{Color.BOLD}{color}  TU DESTINO: {destino}{Color.RESET}")
        print(f"{color}{'═' * 60}{Color.RESET}\n")

        self.voz.dramatico(f"Tu destino ha sido revelado. Eres... {destino}")

        self.efectos.escribir_lento(f"  {descripcion}", delay=0.03, color=color)

        # Estadísticas finales
        print(f"\n{Color.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"║  {Color.BOLD}REGISTRO DEL ALMA{Color.RESET}{Color.CYAN}                                          ║")
        print(f"╠══════════════════════════════════════════════════════════════╣")
        print(f"║  Nombre: {self.jugador.nombre:<47}  ║")
        print(f"║  Karma Final: {self.jugador.karma}%{' ' * (43 - len(str(self.jugador.karma)))} ║")
        print(f"║  Misterios Resueltos: {self.jugador.misterios_resueltos:<33}  ║")
        print(f"║  Destino: {destino:<45}  ║")
        print(f"╚══════════════════════════════════════════════════════════════╝{Color.RESET}")

        # Mensaje final de Jorge
        mensajes_finales = [
            "El viaje termina, pero el camino continúa.",
            "Recuerda: cada decisión escribe tu historia.",
            "Hasta que nos volvamos a encontrar, viajero.",
            "El oráculo ha hablado. El resto depende de ti."
        ]

        self.voz.hablar(random.choice(mensajes_finales))
        print(f"\n{Color.DIM}  Gracias por consultar El Oráculo de Jorge.{Color.RESET}\n")

    def menu_principal(self) -> str:
        """Muestra el menú principal."""
        print(f"""
{Color.CYAN}╔══════════════════════════════════════════════════════════════════════════════╗
║  {Color.AMARILLO}¿Qué deseas hacer?{Color.RESET}{Color.CYAN}                                                        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Color.VERDE}[1]{Color.RESET} Consultar al oráculo{Color.CYAN}                                                  ║
║  {Color.VERDE}[2]{Color.RESET} Ver el estado de tu alma{Color.CYAN}                                              ║
║  {Color.VERDE}[3]{Color.RESET} Escuchar una profecía{Color.CYAN}                                                 ║
║  {Color.VERDE}[4]{Color.RESET} Conocer tu destino final{Color.CYAN}                                              ║
║  {Color.ROJO}[0]{Color.RESET} Abandonar el oráculo{Color.CYAN}                                                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
{Color.RESET}""")
        return input(f"{Color.VERDE}  ➤ {Color.RESET}").strip()

    def profecia_aleatoria(self) -> None:
        """Genera una profecía aleatoria."""
        profecias = [
            "El camino que evitas es el que más necesitas recorrer.",
            "Tres lunas pasarán antes de que la verdad se revele.",
            "Cuida de quien te ofrece todo sin pedir nada.",
            "El número siete será significativo en tu futuro cercano.",
            "Una persona del pasado regresará con noticias inesperadas.",
            "La respuesta que buscas está en la pregunta que temes hacer.",
            "Antes del amanecer de la próxima estación, una puerta se abrirá.",
            "El silencio te dirá más que mil palabras.",
            "Lo que consideras tu debilidad es tu mayor fortaleza oculta.",
            "Un objeto perdido regresará de forma inesperada."
        ]

        self.efectos.limpiar_pantalla()
        self.efectos.efecto_mistico()

        profecia = random.choice(profecias)
        print(f"\n{Color.MAGENTA}✧ ═══════════════════════════════════════════════════════════ ✧{Color.RESET}")
        print(f"{Color.BOLD}{Color.AMARILLO}                    PROFECÍA DEL ORÁCULO{Color.RESET}")
        print(f"{Color.MAGENTA}✧ ═══════════════════════════════════════════════════════════ ✧{Color.RESET}\n")

        self.voz.susurrar(profecia)
        self.efectos.escribir_lento(f'    "{profecia}"', delay=0.05, color=Color.CYAN)

        print(f"\n{Color.DIM}    Medita estas palabras con cuidado...{Color.RESET}\n")
        time.sleep(2)

    def jugar(self) -> None:
        """Loop principal del juego."""
        self.inicio()

        eventos_disponibles = self.eventos.copy()
        random.shuffle(eventos_disponibles)

        while True:
            self.efectos.limpiar_pantalla()
            print(ORACULO_ASCII)

            opcion = self.menu_principal()

            if opcion == '1':
                if eventos_disponibles:
                    evento = eventos_disponibles.pop()
                    self.ejecutar_evento(evento)
                else:
                    print(f"\n{Color.AMARILLO}  El oráculo ha agotado sus misterios por hoy.{Color.RESET}")
                    self.voz.hablar("No quedan más misterios que revelar. Es hora de conocer tu destino.")
                    time.sleep(2)

            elif opcion == '2':
                self.efectos.limpiar_pantalla()
                self.mostrar_estado()
                self.voz.hablar(f"Tu karma actual es de {self.jugador.karma} por ciento.")
                input(f"\n{Color.DIM}  Presiona Enter para continuar...{Color.RESET}")

            elif opcion == '3':
                self.profecia_aleatoria()
                input(f"\n{Color.DIM}  Presiona Enter para continuar...{Color.RESET}")

            elif opcion == '4':
                if self.jugador.misterios_resueltos < 3:
                    print(f"\n{Color.ROJO}  Debes resolver al menos 3 misterios antes de conocer tu destino.{Color.RESET}")
                    self.voz.hablar("Aún no has enfrentado suficientes pruebas. Vuelve cuando estés listo.")
                    time.sleep(2)
                else:
                    self.final_del_juego()
                    break

            elif opcion == '0':
                self.voz.hablar("Hasta pronto, viajero. El oráculo siempre estará aquí.")
                print(f"\n{Color.MAGENTA}  ✧ El oráculo se desvanece en las sombras... ✧{Color.RESET}\n")
                break

            else:
                print(f"\n{Color.ROJO}  Opción no válida. Jorge espera una respuesta válida.{Color.RESET}")
                time.sleep(1)

# ═══════════════════════════════════════════════════════════════════════════════
# PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    """Función principal."""
    try:
        oraculo = Oraculo()
        oraculo.jugar()
    except KeyboardInterrupt:
        VozJorge.hablar("Hasta pronto.", velocidad=200)
        print(f"\n\n{Color.DIM}  El oráculo se cierra abruptamente...{Color.RESET}\n")
        sys.exit(0)

if __name__ == "__main__":
    main()
