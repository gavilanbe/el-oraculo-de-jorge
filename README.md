<div align="center">

<img src="docs/screenshots/01-title.png" alt="El Oráculo de Jorge" width="640">

# 🔮 El Oráculo de Jorge

**Misterio, dilemas morales y karma, narrados por un oráculo con voz propia.**

![lenguaje](https://img.shields.io/badge/Python-3.8+-3776ab?style=flat-square)
![terminal](https://img.shields.io/badge/terminal-TUI-444?style=flat-square)
![deps](https://img.shields.io/badge/sin_deps-2e8038?style=flat-square)
![licencia](https://img.shields.io/badge/licencia-MIT-e8b050?style=flat-square)

</div>

---

## 🔮 Qué es esto

El Oráculo de Jorge es una aventura narrativa de texto que se juega en la terminal. Te enfrentas a una serie de eventos de misterio y dilemas morales, y cada decisión que tomas altera tu **karma** y la forma en que el oráculo te responde. Tus elecciones se acumulan y conducen a uno de varios desenlaces posibles.

El oráculo no solo escribe: **habla**. En macOS usa el comando `say` con la voz "Jorge" para narrar en voz alta, acompañado de efectos visuales en la terminal —escritura lenta tipo máquina de escribir, destellos místicos y color ANSI—. En otros sistemas el juego funciona exactamente igual, solo que en silencio.

## 📖 La historia

> Has encontrado un lugar entre mundos, donde las preguntas encuentran respuestas... aunque no siempre las que deseas. El oráculo conoce tu nombre y mide el peso de tu alma. Cada decisión inclina la balanza hacia la luz o hacia la sombra, y al final tu karma decidirá tu destino: el Iluminado, el Noble, el Neutral, el Sombrío o el Oscuro.

## 🎮 Cómo se juega

| Tecla | Acción |
|---|---|
| `1` – `n` + `Enter` | Elegir una opción del evento |
| `0` + `Enter` | Consultar tu karma actual |
| `Enter` | Continuar entre escenas |

## 🚀 Cómo ejecutar

```bash
git clone https://github.com/gavilanbe/el-oraculo-de-jorge.git
cd el-oraculo-de-jorge
python3 el_oraculo_de_jorge.py
```

Requiere Python 3.8+. La voz hablada usa el comando `say` de macOS; en otros sistemas el juego sigue funcionando en silencio.

## 📸 Captura

![gameplay](docs/screenshots/02-play.png)

## 🛠️ Bajo el capó

- Python 3.8+ con solo la librería estándar (sin dependencias externas).
- Sistema de karma que ramifica las respuestas del oráculo y el desenlace final.
- Color ANSI y efectos de terminal: escritura lenta, parpadeo, barras de progreso y efectos místicos animados.
- `subprocess` + `say -v Jorge` (macOS) para la voz hablada del oráculo.

## 📦 Créditos

Parte de mi colección de juegos. Publicado por [**@gavilanbe**](https://github.com/gavilanbe).

## 📄 Licencia

[MIT](LICENSE)
