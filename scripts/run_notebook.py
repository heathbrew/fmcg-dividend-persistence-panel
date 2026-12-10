"""Re-execute the extended-test notebook headlessly (about 30 seconds).
    python scripts/run_notebook.py [output.ipynb]
Run from the repository root; figures are rewritten to figures_ext/."""
import sys
import nbformat
from nbclient import NotebookClient

src = "Part3_Extended_Test_Notebook.ipynb"
out = sys.argv[1] if len(sys.argv) > 1 else src
nb = nbformat.read(src, as_version=4)
NotebookClient(nb, timeout=900, kernel_name="python3").execute()
nbformat.write(nb, out)
print("executed", len(nb.cells), "cells ->", out)
