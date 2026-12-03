#!/usr/bin/env python3
"""Reel "eeeeyyy ¡pará! mirá esto": réplica del trend de referencia con las fotos de Nido.

Los tiempos copian los del video de referencia cuadro a cuadro, así el audio del trend
(assets/audio/referencia.m4a) cae justo en cada corte y en cada palabra.

Uso: python3 build.py   (desde la carpeta mira-esto/)
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACA = 8.80          # termina el audio del trend: placa final lisa con el logo
DUR = 10.0

# ---------------------------------------------------------------- tiempos del original
SALUDO = "Heeeeeyyy"
saludo_t = [round(0.03 + i * 0.42 / (len(SALUDO) - 1), 3) for i in range(len(SALUDO))]   # 0.03 → 0.45
SALUDO_FIN = 0.5
PARA = [(0.70, 640, 430), (0.80, 120, 990), (0.90, 470, 1190), (1.10, 560, 1530)]   # t, x, y del "¡pará!"
GRILLA, GRILLA_FIN = 1.5, 2.27
MIRA_T = 1.75
# fotos de a una: (archivo, inicio, x, y del "esto")
FOTOS = [("f1", 2.27, 820, 1640), ("f2", 3.0, 260, 360), ("f3", 3.6, 270, 330), ("f4", 4.27, 830, 520),
         ("f5", 4.8, 540, 1700), ("f6", 5.4, 260, 300), ("f9", 6.0, 150, 990)]
FINAL = 6.67
Y_TXT = "aaaaaannnddd"
y_t = [round(6.72 + i * 0.6 / (len(Y_TXT) - 1), 3) for i in range(len(Y_TXT))]   # 6.72 → 7.32
Y_FIN = 7.97
ESTO_FINAL = (8.2, 540, 640)


def spans(text, p):
    return "".join(f'<span id="{p}{i}" class="ch">{html.escape(c)}</span>' for i, c in enumerate(text))


videos, js = "", []
tiles = "".join(
    f'<img class="tile" src="assets/fotos/f{i + 1}.jpg" style="left:{(i % 3) * 362}px; top:{(i // 3) * 642}px" alt="" />'
    for i in range(9))

for k, (f, t, x, y) in enumerate(FOTOS):
    end = FOTOS[k + 1][1] if k + 1 < len(FOTOS) else FINAL
    videos += f'''
      <img id="p-{f}" class="clip foto" src="assets/fotos/{f}.jpg" data-start="{t:.2f}" data-duration="{end - t:.2f}" data-track-index="0" alt="" />
      <div id="e-{f}" class="clip esto" data-start="{t:.2f}" data-duration="{end - t:.2f}" data-track-index="2" data-track-kind="graphics" style="left:{x - 200}px; top:{y}px">this</div>'''
    js.append(f'tl.fromTo("#p-{f}", {{ scale: 1.0 }}, {{ scale: 1.04, duration: {end - t:.2f}, ease: "none" }}, {t:.2f});')

para_html = "".join(
    f'<div id="pa{i}" class="para" style="left:{x - 200}px; top:{y}px">Stop!</div>' for i, (_, x, y) in enumerate(PARA))
for i, (t, _, _) in enumerate(PARA):
    js.append(f'tl.set("#pa{i}", {{ opacity: 1 }}, {t});')
    if i + 1 < len(PARA):
        js.append(f'tl.set("#pa{i}", {{ opacity: 0 }}, {PARA[i + 1][0]});')
js += [f'tl.set("#s{i}", {{ opacity: 1 }}, {t});' for i, t in enumerate(saludo_t)]
js.append(f'tl.to("#saludo", {{ opacity: 0, duration: 0.1 }}, {SALUDO_FIN});')
js += [f'tl.set("#y{i}", {{ opacity: 1 }}, {t});' for i, t in enumerate(y_t)]
js.append(f'tl.to("#ys", {{ opacity: 0, duration: 0.12 }}, {Y_FIN});')
js.append(f'tl.fromTo("#p-final", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {PLACA - FINAL:.2f}, ease: "none" }}, {FINAL});')
js.append(f'tl.fromTo("#logo", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power2.out" }}, {PLACA + 0.1:.2f});')
js.append(f'tl.fromTo("#grilla", {{ scale: 1.06 }}, {{ scale: 1.0, duration: {GRILLA_FIN - GRILLA:.2f}, ease: "power2.out" }}, {GRILLA});')
all_js = "\n".join("      " + x for x in js)

doc = f'''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Comfortaa"; src: url("assets/fonts/Comfortaa-VariableFont_wght.ttf") format("truetype"); font-weight: 100 900; }}
      @font-face {{ font-family: "Playfair Display Italic"; src: url("assets/fonts/playfair-display-latin-500-italic.woff2") format("woff2"); font-weight: 500; font-style: italic; }}
      /* paleta del design system Nido */
      :root {{ --pincipal: #9b4c26; --secundario: #7b745a; --terciario: #e0b7a6; --blanco: #ffffff; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--blanco); }}
      body {{ font-family: "Comfortaa", sans-serif; color: var(--pincipal); }}
      .ch {{ opacity: 0; }}
      /* borde blanco nítido, sin difuminados */

      #apertura {{ position: absolute; inset: 0; background: var(--terciario); z-index: 3; }}
      #saludo {{ position: absolute; left: 150px; top: 780px; font-size: 92px; font-weight: 700; letter-spacing: -0.01em; }}
      .para {{ position: absolute; width: 400px; text-align: center; font-size: 96px; font-weight: 700; color: var(--pincipal); opacity: 0; }}

      #grilla {{ position: absolute; inset: 0; background: var(--blanco); z-index: 3; overflow: hidden; }}
      .tile {{ position: absolute; width: 356px; height: 636px; object-fit: cover; }}
      #mira {{ position: absolute; left: 0; top: 760px; width: 1080px; text-align: center; font-size: 96px; font-weight: 700; z-index: 4; }}

      .foto, #p-final {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .esto {{ position: absolute; width: 400px; text-align: center; font-family: "Playfair Display Italic", serif; font-style: italic; font-weight: 500;
        font-size: 84px; z-index: 2; }}
      #placa {{ position: absolute; inset: 0; background: var(--terciario); z-index: 5; }}
      #logo {{ position: absolute; left: 410px; top: 870px; width: 260px; height: auto; }}
      #ys {{ position: absolute; left: 0; top: 560px; width: 1080px; text-align: center; font-size: 120px; font-weight: 700; letter-spacing: -0.02em; z-index: 2; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.2f}" data-width="1080" data-height="1920">
      <audio id="referencia" class="clip" src="assets/audio/referencia.m4a" data-start="0" data-duration="{PLACA:.2f}" data-track-index="10" data-volume="1"></audio>

      <div id="apertura" class="clip" data-start="0" data-duration="{GRILLA:.2f}" data-track-index="1" data-track-kind="graphics">
        <div id="saludo">{spans(SALUDO, "s")}</div>
        {para_html}
      </div>

      <div id="grilla" class="clip" data-start="{GRILLA:.2f}" data-duration="{GRILLA_FIN - GRILLA:.2f}" data-track-index="1" data-track-kind="graphics">{tiles}</div>
      <div id="mira" class="clip" data-start="{MIRA_T:.2f}" data-duration="{GRILLA_FIN - MIRA_T:.2f}" data-track-index="2" data-track-kind="graphics">look at</div>
{videos}

      <img id="p-final" class="clip" src="assets/fotos/f8.jpg" data-start="{FINAL:.2f}" data-duration="{PLACA - FINAL:.2f}" data-track-index="0" alt="" />
      <div id="ys" class="clip" data-start="{FINAL:.2f}" data-duration="{Y_FIN + 0.12 - FINAL:.2f}" data-track-index="2" data-track-kind="graphics">{spans(Y_TXT, "y")}</div>
      <div id="e-final" class="clip esto" data-start="{ESTO_FINAL[0]:.2f}" data-duration="{PLACA - ESTO_FINAL[0]:.2f}" data-track-index="2" data-track-kind="graphics" style="left:{ESTO_FINAL[1] - 200}px; top:{ESTO_FINAL[2]}px">this</div>
      <div id="placa" class="clip" data-start="{PLACA:.2f}" data-duration="{DUR - PLACA:.2f}" data-track-index="3" data-track-kind="graphics">
        <img id="logo" src="assets/logo-nido-home-deco-pincipal.png" alt="nido home &amp; deco" />
      </div>
    </div>

    <script>
      const tl = gsap.timeline({{ paused: true }});
{all_js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
(ROOT / "index.html").write_text(doc)
print("ok", DUR)
