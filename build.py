import json
import shutil
from datetime import date
from pathlib import Path
from jinja2 import Template

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "dias.json"
TEMPLATE_PATH = BASE_DIR / "templates" / "index.html"
ASSETS_DIR = BASE_DIR / "assets"
OUT_DIR = BASE_DIR / "docs"


def cargar_dias(ruta: Path) -> list[dict]:
    with ruta.open("r", encoding="utf-8") as f:
        return json.load(f)


def marcar_desbloqueo(dias: list[dict], fecha_referencia: date) -> list[dict]:
    procesados = []
    for item in dias:
        fecha_dia = date.fromisoformat(item["fecha_desbloqueo"])
        copia = dict(item)
        copia["desbloqueado"] = fecha_referencia >= fecha_dia
        procesados.append(copia)
    return procesados


def copiar_assets() -> None:
    destino_assets = OUT_DIR / "assets"
    if destino_assets.exists():
        shutil.rmtree(destino_assets)
    if ASSETS_DIR.exists():
        shutil.copytree(ASSETS_DIR, destino_assets)


def generar_sitio(fecha_referencia: date | None = None) -> None:
    if fecha_referencia is None:
        fecha_referencia = date.today()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    dias = marcar_desbloqueo(cargar_dias(DATA_PATH), fecha_referencia)
    template = Template(TEMPLATE_PATH.read_text(encoding="utf-8"))

    html_final = template.render(
        dias=dias,
        titulo="Nuestro Calendario de Adviento",
    )
    (OUT_DIR / "index.html").write_text(html_final, encoding="utf-8")
    copiar_assets()
    print(f"Listo: generado {OUT_DIR / 'index.html'} para la fecha {fecha_referencia}")


if __name__ == "__main__":
    generar_sitio()