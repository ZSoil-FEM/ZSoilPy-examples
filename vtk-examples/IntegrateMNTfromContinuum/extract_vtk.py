import os
import sys

# This example's own folder -- anchor the zsoil-files/ and pv/ paths below to
# it (rather than leaving them as bare relative strings resolved against the
# current working directory) so the script works no matter where it's run from.
HERE = os.path.dirname(os.path.realpath(__file__))

# vtk-examples/, where zsoil_to_vtk.py and zsoil_output_env.py live:
sys.path.append(os.path.join(HERE, os.pardir))

from zsoil_to_vtk import export_to_vtk

PROJECT = os.path.join(HERE, "zsoil-files", "3Dtunnel")
OUTDIR = os.path.join(HERE, "pv")

export_to_vtk(
    PROJECT,
    outdir=OUTDIR,
    steps=[2],                    # default: every converged step
    groups=["VOLUMICS"],        # default: every group present
    # nodal_arrays=["DISP_TRA", "PPRESS"],   # default: DISP_TRA, PPRESS, PRES_HEAD
    # element_arrays={"VOLUMICS": ["STRESSES", "PLA_CODE"]},  # default: see zsoil_to_vtk.DEFAULT_ELEMENT_ARRAYS
)
export_to_vtk(
    PROJECT,
    outdir=OUTDIR,
    steps=[2],                    # default: every converged step
    groups=["SHELLS"],        # default: every group present
    include_inactive=True,
    # nodal_arrays=["DISP_TRA", "PPRESS"],   # default: DISP_TRA, PPRESS, PRES_HEAD
    # element_arrays={"VOLUMICS": ["STRESSES", "PLA_CODE"]},  # default: see zsoil_to_vtk.DEFAULT_ELEMENT_ARRAYS
)
