"""
Make sure the zsoil-output package's C_* result-reading modules (C_Mesh,
C_HistoryOfExecution, C_NodalResults, ...) can be imported.

zsoil-output is pip-installable (`pip install
git+https://github.com/ZSoil-FEM/zsoil-output.git`); if it's already
installed in the current environment, ensure_zsoil_output_on_path() is a
no-op. Otherwise it falls back to locating the copy shipped inside a ZSoil
installation and adding that to sys.path directly.

Every example script in this folder calls ensure_zsoil_output_on_path()
before importing anything from zsoil-output. If you haven't pip-installed
it, point these examples at your own ZSoil installation instead, either:

  * set the ZSOIL_OUTPUT_PATH environment variable to your zsoil-output
    folder, e.g.
        setx ZSOIL_OUTPUT_PATH "C:\\Program Files\\ZSoil\\Tools v2026\\zsoil-output"
  * or edit DEFAULT_ZSOIL_OUTPUT_PATH below.
"""
import importlib.util
import os
import sys

DEFAULT_ZSOIL_OUTPUT_PATH = r"C:\Program Files\ZSoil\Tools v2026\zsoil-output"


def ensure_zsoil_output_on_path():
    # Already pip-installed (or otherwise importable) in this environment --
    # nothing to do. C_Mesh is as good a marker module as any other.
    if importlib.util.find_spec("C_Mesh") is not None:
        return

    path = os.path.normpath(os.environ.get("ZSOIL_OUTPUT_PATH", DEFAULT_ZSOIL_OUTPUT_PATH))
    if not os.path.isdir(path):
        raise FileNotFoundError(
            "zsoil-output not found. It isn't pip-installed in this "
            "environment (pip install "
            "git+https://github.com/ZSoil-FEM/zsoil-output.git), and no "
            "copy was found at '%s' either. Set the ZSOIL_OUTPUT_PATH "
            "environment variable, or edit DEFAULT_ZSOIL_OUTPUT_PATH in "
            "zsoil_output_env.py, to point at your ZSoil installation's "
            "Tools/zsoil-output folder." % path
        )
    if path not in sys.path:
        sys.path.append(path)
