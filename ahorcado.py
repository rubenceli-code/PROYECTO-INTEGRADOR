"""Ahorcado Educativo: práctica de vocabulario de programación y tecnología.

Proyecto Integrador - Lógica de Programación.
Autor: Ruben Dario Celi Huanca
Requisitos: Python 3.10 o superior. Solo utiliza la biblioteca estándar.

El programa funciona localmente en una terminal. No solicita datos personales,
no se conecta a Internet y no guarda información del jugador.
"""

import random
import unicodedata

# Banco de palabras con su categoría y una pista pedagógica breve.
BANCO_PALABRAS = {
    "Programación": [
        ("dato", "Unidad de información que procesa un programa."),
        ("lista", "Estructura que permite guardar varios elementos en orden."),
        ("bucle", "Estructura que repite instrucciones."),
        ("clase", "Plantilla para crear objetos en programación orientada a objetos."),
        ("funcion", "Bloque reutilizable que realiza una tarea."),
        ("variable", "Espacio con nombre donde se almacena un valor."),
        ("algoritmo", "Conjunto ordenado y finito de pasos para resolver un problema."),
        ("condicion", "Expresión que se evalúa como verdadera o falsa."),
        ("depuracion", "Proceso de localizar y corregir errores en un programa."),
        ("programacion", "Actividad de diseñar instrucciones para una computadora."),
    ],
    "Tecnología": [
        ("nube", "Servicio que permite almacenar o procesar información por Internet."),
        ("robot", "Máquina programable que puede realizar tareas."),
        ("sensor", "Dispositivo que detecta cambios del entorno."),
        ("internet", "Red mundial que conecta dispositivos y servicios."),
        ("software", "Conjunto de programas e instrucciones de un equipo."),
        ("hardware", "Componentes físicos de una computadora."),
        ("interfaz", "Medio por el que una persona interactúa con un sistema."),
        ("ciberseguridad", "Prácticas para proteger sistemas, redes y datos."),
        ("inteligencia", "Capacidad que forma parte del nombre de una rama tecnológica artificial."),
    ],
}

DIFICULTADES = {
    "1": ("Fácil", 8, 3, 6),
    "2": ("Normal", 6, 6, 10),
    "3": ("Difícil", 5, 9, 30),
}


def normalizar(texto: str) -> str:
    """Pasa a minúsculas y elimina tildes, conservando la letra ñ."""
    texto = texto.lower().replace("ñ", "\u0000")
    descompuesto = unicodedata.normalize("NFD", texto)
    limpio = "".join(c for c in descompuesto if unicodedata.category(c) != "Mn")
    return limpio.replace("\u0000", "ñ")


def seleccionar_palabra(categoria: str, dificultad: str, rng=None):
    """Devuelve (palabra, pista) según categoría y rango de longitud."""
    rng = rng or random
    if dificultad not in DIFICULTADES:
        raise ValueError("Dificultad no reconocida")
    _, _, minimo, maximo = DIFICULTADES[dificultad]
    if categoria == "Aleatoria":
        candidatas = [item for grupo in BANCO_PALABRAS.values() for item in grupo]
    else:
        candidatas = BANCO_PALABRAS.get(categoria, [])
    candidatas = [item for item in candidatas if minimo <= len(normalizar(item[0])) <= maximo]
    if not candidatas:
        # Si una categoría no contiene palabras del rango, se usa su banco completo.
        candidatas = BANCO_PALABRAS.get(categoria, []) if categoria != "Aleatoria" else [
            item for grupo in BANCO_PALABRAS.values() for item in grupo
        ]
    if not candidatas:
        raise ValueError("No existen palabras disponibles para la selección")
    return rng.choice(candidatas)


class PartidaAhorcado:
    """Contiene el estado y las reglas de una partida individual."""
    def __init__(self, palabra: str, pista: str, intentos: int):
        self.palabra = palabra.lower()
        self.palabra_normalizada = normalizar(palabra)
        self.pista = pista
        self.intentos_iniciales = intentos
        self.intentos = intentos
        self.letras = set()
        self.pista_usada = False
        self.estado = "en_curso"

    def progreso(self) -> str:
        """Muestra letras descubiertas y guiones para las restantes."""
        salida = []
        for original, comparable in zip(self.palabra, self.palabra_normalizada):
            salida.append(original if comparable in self.letras else "_")
        return " ".join(salida)

    def palabra_completa(self) -> bool:
        return all(letra in self.letras for letra in set(self.palabra_normalizada))

    def adivinar(self, entrada: str) -> str:
        """Procesa una entrada. Retorna invalida, repetida, acierto, error, victoria o derrota."""
        letra = normalizar(entrada.strip())
        if len(letra) != 1 or not letra.isalpha():
            return "invalida"
        if self.estado != "en_curso":
            return self.estado
        if letra in self.letras:
            return "repetida"
        self.letras.add(letra)
        if letra in self.palabra_normalizada:
            if self.palabra_completa():
                self.estado = "victoria"
                return "victoria"
            return "acierto"
        self.intentos -= 1
        if self.intentos <= 0:
            self.intentos = 0
            self.estado = "derrota"
            return "derrota"
        return "error"

    def usar_pista(self) -> str:
        """Entrega la pista una sola vez y consume un intento."""
        if self.estado != "en_curso":
            return "finalizada"
        if self.pista_usada:
            return "usada"
        self.pista_usada = True
        self.intentos -= 1
        if self.intentos <= 0:
            self.intentos = 0
            self.estado = "derrota"
        return "ok"

    def puntaje(self) -> int:
        """Puntaje simple: recompensa por ganar y por conservar intentos."""
        if self.estado != "victoria":
            return 0
        return 50 + self.intentos * 10 - (10 if self.pista_usada else 0)


def mostrar_instrucciones():
    print("\nCÓMO JUGAR")
    print("1. Elige una categoría y un nivel de dificultad.")
    print("2. Escribe una letra por turno para descubrir la palabra.")
    print("3. Una letra incorrecta resta un intento; una repetida no penaliza.")
    print("4. Escribe ? para solicitar la pista: consume un intento.")
    print("5. Ganas al descubrir todas las letras antes de quedarte sin intentos.")
    print("Nota: las tildes se aceptan como equivalentes; la ñ se mantiene diferente de la n.")


def jugar_ronda(entrada=input, salida=print):
    """Configura e inicia una ronda. Devuelve resultado y puntaje."""
    salida("\nCATEGORÍA: 1) Programación  2) Tecnología  3) Aleatoria")
    op_cat = entrada("Selecciona categoría: ").strip()
    categoria = {"1": "Programación", "2": "Tecnología", "3": "Aleatoria"}.get(op_cat)
    if categoria is None:
        salida("Opción no válida. Se seleccionará categoría Aleatoria.")
        categoria = "Aleatoria"

    salida("DIFICULTAD: 1) Fácil  2) Normal  3) Difícil")
    op_dif = entrada("Selecciona dificultad: ").strip()
    if op_dif not in DIFICULTADES:
        salida("Opción no válida. Se utilizará nivel Normal.")
        op_dif = "2"
    nombre_dif, intentos, _, _ = DIFICULTADES[op_dif]
    palabra, pista = seleccionar_palabra(categoria, op_dif)
    partida = PartidaAhorcado(palabra, pista, intentos)
    salida(f"\nCategoría: {categoria} | Nivel: {nombre_dif}")
    salida("La palabra tiene " + str(len(normalizar(palabra))) + " letras.")

    while partida.estado == "en_curso":
        salida("\nPalabra: " + partida.progreso())
        salida(f"Intentos restantes: {partida.intentos}")
        respuesta = entrada("Escribe una letra (o ? para pista): ").strip()
        if respuesta == "?":
            estado_pista = partida.usar_pista()
            if estado_pista == "ok":
                salida("Pista: " + partida.pista + " (se descontó un intento).")
            elif estado_pista == "usada":
                salida("Ya utilizaste la pista en esta ronda.")
            continue
        resultado = partida.adivinar(respuesta)
        mensajes = {
            "invalida": "Entrada no válida: escribe una sola letra.",
            "repetida": "Esa letra ya fue utilizada. No se descuenta un intento.",
            "acierto": "¡Correcto! La letra aparece en la palabra.",
            "error": "La letra no aparece. Se descontó un intento.",
            "victoria": "¡Excelente! Descubriste la palabra.",
            "derrota": "Se agotaron los intentos.",
        }
        salida(mensajes[resultado])

    salida("Palabra correcta: " + palabra.upper())
    puntos = partida.puntaje()
    if partida.estado == "victoria":
        salida(f"Puntaje de la ronda: {puntos}")
    return partida.estado, puntos


def main():
    """Menú principal y resumen de la sesión."""
    partidas = 0
    victorias = 0
    puntos_totales = 0
    print("=" * 54)
    print("       AHORCADO EDUCATIVO: PROGRAMACIÓN Y TECNOLOGÍA")
    print("=" * 54)
    while True:
        print("\nMENÚ PRINCIPAL")
        print("1. Iniciar partida")
        print("2. Ver instrucciones")
        print("3. Ver estadísticas de esta sesión")
        print("4. Salir")
        opcion = input("Selecciona una opción: ").strip()
        if opcion == "1":
            resultado, puntos = jugar_ronda()
            partidas += 1
            if resultado == "victoria":
                victorias += 1
                puntos_totales += puntos
        elif opcion == "2":
            mostrar_instrucciones()
        elif opcion == "3":
            porcentaje = (victorias / partidas * 100) if partidas else 0
            print(f"Partidas: {partidas} | Victorias: {victorias} | Derrotas: {partidas - victorias}")
            print(f"Porcentaje de victorias: {porcentaje:.1f}% | Puntos: {puntos_totales}")
        elif opcion == "4":
            print("Gracias por utilizar Ahorcado Educativo. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Selecciona un número del 1 al 4.")


if __name__ == "__main__":
    main()
