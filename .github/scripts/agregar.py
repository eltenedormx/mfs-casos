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
norm = lambda s: re.sub(r"\W+", " ", s.lower()).strip()
path = "casos-panic.json"
data = json.load(io.open(path, encoding="utf-8"))
# Consenso: la misma reparación para el mismo patrón y equipo suma una confirmación en lugar de duplicarse.
for c in data:
    if c.get("origen") == "comunidad" and c["patron"].lower() == patron.lower() and producto in c["productos"] and norm(c["solucion"]).startswith(norm(solucion)):
        c["confirmaciones"] = c.get("confirmaciones", 1) + 1
        break
else:
    modelo = field("Modelo comercial")
    data.append({"id": f"{patron}@{producto}#issue{os.environ['NUM']}", "patron": patron, "significado": "",
        "productos": [producto], "modelos": [modelo] if modelo else [], "causa": causa,
        "solucion": solucion, "verificacion": verif,
        "causa_en": "", "solucion_en": "", "origen": "comunidad", "confirmaciones": 1,
        "fuente": os.environ["URL"], "conflicto": False})
json.dump(data, io.open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("registrado", patron, producto)
