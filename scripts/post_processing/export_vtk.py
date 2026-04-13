import damask
import numpy as np
import os

# === Define output file ===
OutputFile = 'Polycystal2D_25_load_material_homo.hdf5'

# === Load results ===
res = damask.Result(OutputFile)

# === Add stress and strain data ===
res.add_stress_Cauchy()
res.add_strain()

# === Add equivalent Mises values ===
res.add_equivalent_Mises('sigma')
res.add_equivalent_Mises('epsilon_V^0.0(F)')

# === Export to VTK format ===
res.export_VTK()