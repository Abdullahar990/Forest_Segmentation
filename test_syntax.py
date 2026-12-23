"""Compiles every code cell. Nothing is run: the dataset and weights are not in this repo."""
import json
from pathlib import Path


def test_code_cells_compile():
    notebook = Path(__file__).with_name("22L_6836_DL_Assignment_2.ipynb")
    cells = json.loads(notebook.read_text())["cells"]
    for number, cell in enumerate(cells):
        source = "".join(cell["source"])
        if cell["cell_type"] != "code" or source.startswith("%%"):  # %%writefile holds YAML, not Python
            continue
        lines = [line for line in source.splitlines() if not line.lstrip().startswith(("!", "%"))]
        compile("\n".join(lines), f"cell {number}", "exec")
