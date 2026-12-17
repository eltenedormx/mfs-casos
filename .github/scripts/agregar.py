import json, os, re, sys, io
body = os.environ["BODY"]
def field(label):
    m = re.search(r"### " + re.escape(label) + r"\s*\n+(.*?)(?=\n### |\Z)", body, re.S)
    v = (m.group(1).strip() if m else "")
    return "" if v == "_No response_" else v
patron, producto = field("Patrón del panic"), field("Identificador del equipo")
causa, solucion, verif = field("Causa encontrada"), field("Reparación realizada / dónde buscar"), field("Cómo se verificó")
if not (patron and producto and causa and solucion):
    sys.exit("Faltan campos obligatorios")
path = "casos-panic.json"
data = json.load(io.open(path, encoding="utf-8"))
modelo = field("Modelo comercial")
data.append({"id": f"{patron}@{producto}#issue{os.environ['NUM']}", "patron": patron, "significado": "",
    "productos": [producto], "modelos": [modelo] if modelo else [], "causa": causa,
    "solucion": f"{solucion} (verificado: {verif})" if verif else solucion,
    "causa_en": "", "solucion_en": "", "origen": "comunidad",
    "fuente": os.environ["URL"], "conflicto": False})
json.dump(data, io.open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("agregado", patron, producto)
