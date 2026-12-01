import json
import shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "dias.json"
TEMPLATES_DIR = BASE_DIR / "templates"
ASSETS_DIR = BASE_DIR / "assets"
DOCS_DIR = BASE_DIR / "docs"
DOCS_DATA_DIR = DOCS_DIR / "data"
DOCS_ASSETS_DIR = DOCS_DIR / "assets"


def main():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    if isinstance(raw_data, list):
        titulo = "El Calendario de Lu"
        dias = raw_data
        json_para_docs = {"titulo": titulo, "dias": dias}
    else:
        titulo = raw_data.get("titulo", "El Calendario de Lu")
        dias = raw_data.get("dias", [])
        json_para_docs = {"titulo": titulo, "dias": dias}

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Guardar dias.json normalizado en docs/data/dias.json para lectura en vivo
    with open(DOCS_DATA_DIR / "dias.json", "w", encoding="utf-8") as f:
        json.dump(json_para_docs, f, ensure_ascii=False, indent=2)

    # Copiar carpeta assets a docs/assets
    if ASSETS_DIR.exists():
        if DOCS_ASSETS_DIR.exists():
            shutil.rmtree(DOCS_ASSETS_DIR)
        shutil.copytree(ASSETS_DIR, DOCS_ASSETS_DIR)

    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))
    template = env.get_template("index.html")

    html = template.render(
        titulo=titulo,
        dias=dias,
    )

    with open(DOCS_DIR / "index.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("Compilacion completada en docs/")


if __name__ == "__main__":
    main()