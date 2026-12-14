# Proyecto integrador: El impacto de las nuevas tecnologías en la sociedad

## Solución desarrollada: Ahorcado Educativo

**Autor:** Ruben Dario Celi Huanca  
**Asignatura:** Lógica de Programación  
**Fecha:** 11 de diciembre de 2026

### 1. Objetivo
Desarrollar un prototipo educativo de consola que permita practicar vocabulario básico de programación y tecnología mediante una dinámica de juego, integrando algoritmos, estructuras de datos, condicionales, ciclos, funciones, pruebas y documentación.

### 2. Problema y enfoque social
El aprendizaje inicial de programación puede resultar abstracto si no se acompaña de ejercicios prácticos. Ahorcado Educativo propone una actividad breve y de bajo requerimiento técnico para practicar conceptos. Es un recurso complementario, no sustituye la enseñanza docente ni demuestra por sí solo mejoras de aprendizaje.

### 3. Funcionalidades
- Menú de inicio, instrucciones, estadísticas de la sesión y salida.
- Categorías: Programación, Tecnología y Aleatoria.
- Tres niveles de dificultad.
- Selección aleatoria de palabra y pista asociada.
- Adivinanza de letras, validación y control de repetidas.
- Pista opcional que consume un intento.
- Detección de victoria y derrota.
- Puntaje y estadísticas temporales de la sesión.
- Normalización de tildes conservando la diferencia entre n y ñ.

### 4. Requisitos
- Python 3.10 o superior.
- No utiliza bibliotecas externas.
- Windows: ejecutar `EJECUTAR_JUEGO.bat`; otros sistemas: `python ahorcado.py`.

### 5. Ejecutar pruebas
Desde esta carpeta:

```bash
python -m unittest -v test_ahorcado.py
```

Las pruebas verifican la normalización, selección de palabras, entradas inválidas, repetición de letras, aciertos, errores, uso de pista, victoria, derrota y cálculo de puntaje.

### 6. Estructura

```text
01_GITHUB_PROYECTO/
├── ahorcado.py
├── test_ahorcado.py
├── EJECUTAR_JUEGO.bat
├── EJECUTAR_PRUEBAS.bat
├── README.md
└── docs/
    ├── Diagramas_del_sistema.pdf
    ├── diagrama_casos_uso.png
    ├── diagrama_flujo_general.png
    ├── diagrama_flujo_ronda.png
    └── diagrama_arquitectura.png
```

### 7. Privacidad y uso responsable
La aplicación funciona localmente, no solicita datos personales, no transmite información y no guarda el historial después de cerrar el programa. Se recomienda usarla como recurso voluntario de práctica, con pausas y acompañamiento docente cuando sea necesario.

### 8. Alcance y limitaciones
Es un prototipo de terminal en español con un banco acotado de palabras. No incorpora interfaz gráfica, modo web, seguimiento del progreso a largo plazo, evaluación curricular ni medición empírica del aprendizaje. La efectividad educativa del proyecto no se afirma como demostrada; debe evaluarse con usuarios y actividades de aprendizaje futuras.

### 9. Diagramas
Los diagramas de casos de uso, flujo y arquitectura están en `docs/` y compilados en `docs/Diagramas_del_sistema.pdf`.

### 10. Referencias
- UNESCO. (2023). *Global education monitoring report 2023: Technology in education: A tool on whose terms?* https://unesdoc.unesco.org/ark:/48223/pf0000385723
- Giannakoulas, A., & Xinogalos, S. (2024). Studying the effects of educational games on cultivating computational thinking skills to primary school students: A systematic literature review. *Journal of Computers in Education, 11*, 1283–1325. https://doi.org/10.1007/s40692-023-00300-z
- Videnovik, M., Vold, T., Kiønig, L., Madevska Bogdanova, A., & Trajkovik, V. (2023). Game-based learning in computer science education: A scoping literature review. *International Journal of STEM Education, 10*, Article 54. https://doi.org/10.1186/s40594-023-00447-2
- Python Software Foundation. (2026). *Python documentation: random, unittest and control flow*. https://docs.python.org/3/
- GitHub. (s. f.). *Creating a repository for your project on GitHub*. https://docs.github.com/en/get-started/start-your-journey/creating-a-repository-for-your-project-on-github
