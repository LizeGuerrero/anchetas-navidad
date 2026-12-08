# App de anchetas navideñas (página propia)

Solo la interfaz. Los datos viven en Google (Apps Script de la dueña) y nunca están en este repositorio.
Esta página existe porque Google bloquea el micrófono dentro de las apps de Apps Script; aquí el 🎤 sí funciona.

- `index.html` se genera desde `Formulario.html` del proyecto de Apps Script con `python3 generar.py`
  (agrega un puente que llama a la app de Apps Script con `fetch`).
- Publicación: GitHub Pages desde la rama de este repositorio.
