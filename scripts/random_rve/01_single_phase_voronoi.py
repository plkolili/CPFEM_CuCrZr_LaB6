import damask
import numpy as np

# === Define grid parameters ===
size = np.array([5e-5, 5e-5, 1e-6])  # x,y = 10 μm, z = 1 μm thickness (actual unit is m, so 0.01mm)
cells = [64, 64, 1]                  # Number of cells in z-direction is 1
N_grains = 30                        # Number of grains

# === Generate random seeds ===
seeds = damask.seeds.from_random(size, N_grains, cells)

# === Generate 2D Voronoi polycrystal model ===
grid = damask.GeomGrid.from_Voronoi_tessellation(cells, size, seeds)

# === Save model ===
grid.save(f'Polycystal2D_{N_grains}')  # Save as .vti file
print(grid)

# === Create material configuration ===
CM = damask.ConfigMaterial()
CM['homogenization']['homo'] = {'N_constituents': 1, 'mechanical': {'type': 'pass'}}
CM['phase']['1'] = damask.ConfigMaterial.load('phenopowerlaw_Cu.yaml')

# === Generate random orientations ===
O_1 = damask.Rotation.from_random(100)

# === Add material with orientations ===
CM = CM.material_add(homogenization='homo', phase='1', O=O_1)

# === Save material configuration ===
CM.save('material.yaml')