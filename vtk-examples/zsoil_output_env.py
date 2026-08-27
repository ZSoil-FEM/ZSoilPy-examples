"""
Make sure the zsoil-output package is importable before using it.

zsoil-output is pip-installable (`pip install zsoil-output`, or
`pip install git+https://github.com/ZSoil-FEM/zsoil-output.git`). Once
installed, its result-reading modules are proper submodules of the
zsoil_output package (e.g. `import zsoil_output.C_Mesh as C_Mesh`) - no
sys.path hack needed, and none of the example scripts in this folder do one
for zsoil-output itself.

ensure_zsoil_output_on_path() only exists to turn the bare
"ModuleNotFoundError: No module named 'zsoil_output'" you'd otherwise get
into a message that actually says what to do about it - every example
script in this folder calls it before importing anything from zsoil_output.
"""
import importlib.util


def ensure_zsoil_output_on_path():
    if importlib.util.find_spec("zsoil_output") is not None:
        return
    raise ModuleNotFoundError(
        "zsoil-output isn't installed in this Python environment. Install "
        "it with `pip install zsoil-output` (or `pip install "
        "git+https://github.com/ZSoil-FEM/zsoil-output.git`), and make sure "
        "you're running this script with that same interpreter."
    )
