"""Genera pagina/index.html (la app fuera de Google) a partir de Formulario.html. Ejecutar: python3 pagina/generar.py"""
import pathlib
raiz = pathlib.Path(__file__).resolve().parent.parent  # carpeta del proyecto de Apps Script (plantilla-navidad)
API = 'https://script.google.com/macros/s/AKfycbzkT6jbPqaZ2Nmda6aA15TMMQzdIuU_bUTR3VAFh8jGdYhwLdFoBmyp6FGcQ8IgpwQCWA/exec'
shim = """
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Anchetas navideñas</title>
<script>
  // Fuera de Google no existe google.script.run: se imita llamando a la misma app de Apps Script.
  (function () {
    const API = '%s';
    function llamar(fn, args, ok, mal) {
      fetch(API, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ fn: fn, args: args }) })
        .then((r) => r.json())
        .then((j) => { if (j.ok) { if (ok) ok(j.valor); } else if (mal) mal(new Error(j.error)); })
        .catch(() => { if (mal) mal(new Error('No hay conexión. Intenta otra vez.')); });
    }
    function corredor() {
      let ok = null, mal = null, p;
      const base = {
        withSuccessHandler(f) { ok = f; return p; },
        withFailureHandler(f) { mal = f; return p; },
      };
      p = new Proxy(base, { get: (t, k) => (k in t ? t[k] : (...args) => llamar(k, args, ok, mal)) });
      return p;
    }
    window.google = { script: { get run() { return corredor(); } } };
  })();
</script>""" % API
html = (raiz / 'Formulario.html').read_text(encoding='utf-8')
assert html.count('<meta charset="utf-8">') == 1
(raiz / 'pagina' / 'index.html').write_text(html.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + shim, 1), encoding='utf-8')
print('pagina/index.html listo')
