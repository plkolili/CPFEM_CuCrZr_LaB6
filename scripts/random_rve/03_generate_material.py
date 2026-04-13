import damask

# === Load geometry file ===
gridfile = damask.GeomGrid.load('Polycystal2D_two_phase_dx.vti')

# === Create material configuration ===
CM = damask.ConfigMaterial()

# === Define homogenization for two-phase material ===
CM['homogenization']['direct'] = {'N_constituents': 2, 'mechanical': {'type': 'pass'}}

# === Load phase properties ===
CM['phase']['1'] = damask.ConfigMaterial.load('pheno_large_grain.yaml')
CM['phase']['2'] = damask.ConfigMaterial.load('pheno_small_grain.yaml')

# === Generate random orientations ===
O_1 = damask.Rotation.from_random(21)
O_2 = damask.Rotation.from_random(93)

# === Add materials with orientations ===
CM = CM.material_add(homogenization='direct', phase='1', O=O_1)
CM = CM.material_add(homogenization='direct', phase='2', O=O_2)

# === Save material configuration ===
CM.save('material_dx_two.yaml')