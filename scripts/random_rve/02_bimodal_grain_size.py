import damask
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle  # For visualization validation

# ==============================================================================
# 1. Define model parameters (user-modifiable)
# ==============================================================================

# -- Geometry and grid --
size = np.array([100e-6, 100e-6, 1e-6])  # Simulation domain size: x,y = 100 μm, z = 1 μm (quasi-2D)
cells = [256, 256, 1]                    # Grid resolution

# -- Microstructure statistics --
vol_frac_small = 0.15     # Target volume fraction for small grain regions (15%)
num_small_regions = 10    # Number of random regions to distribute the 15% volume fraction

# -- Target grain sizes --
avg_size_large = 20e-6    # Average grain size in large grain regions (20 μm)
avg_size_small = 4e-6     # Average grain size in small grain regions (4 μm)

# ==============================================================================
# 2. Randomly generate small grain region geometries ("islands" positions and sizes)
# ==============================================================================
print(f"Planning {num_small_regions} randomly distributed small grain regions...")

total_area = size[0] * size[1]
avg_area_per_small_region = total_area * vol_frac_small / num_small_regions

small_regions_geometries = []
total_actual_area_small = 0

for i in range(num_small_regions):
    rand_factor = 0.8 + 0.4 * np.random.rand()
    side_length = np.sqrt(avg_area_per_small_region) * rand_factor
    region_size = np.array([side_length, side_length])

    center_x = region_size[0]/2 + np.random.rand() * (size[0] - region_size[0])
    center_y = region_size[1]/2 + np.random.rand() * (size[1] - region_size[1])

    bounds = [
        center_x - region_size[0] / 2, center_x + region_size[0] / 2,
        center_y - region_size[1] / 2, center_y + region_size[1] / 2,
    ]

    region_area = region_size[0] * region_size[1]
    small_regions_geometries.append({'bounds': bounds, 'area': region_area})
    total_actual_area_small += region_area

actual_area_frac_small = total_actual_area_small / total_area
print(f"Planning complete. Actual small grain region area fraction: {actual_area_frac_small:.3f} (target: {vol_frac_small})")

# ==============================================================================
# 3. Generate Voronoi seed points in different regions
# ==============================================================================
print("Generating Voronoi seed points...")

# -- Generate high-density seeds in small grain "islands" --
coords_small_list = []
for region in small_regions_geometries:
    bounds = region['bounds']
    region_area = (bounds[1] - bounds[0]) * (bounds[3] - bounds[2])
    num_seeds_in_region = max(1, int(region_area / (avg_size_small**2)))
    coords = np.random.rand(num_seeds_in_region, 3)
    coords[:, 0] = coords[:, 0] * (bounds[1] - bounds[0]) + bounds[0]
    coords[:, 1] = coords[:, 1] * (bounds[3] - bounds[2]) + bounds[2]
    coords[:, 2] *= size[2]
    coords_small_list.append(coords)

coords_small = np.vstack(coords_small_list) if coords_small_list else np.empty((0,3))

# -- Generate low-density seeds in large grain matrix (accept-reject sampling) --
area_large_region = total_area - total_actual_area_small
num_seeds_large_target = int(area_large_region / (avg_size_large**2))

coords_large_list = []
accepted_seeds_count = 0

while accepted_seeds_count < num_seeds_large_target:
    candidate_coord = np.random.rand(1, 3) * size
    is_in_small_region = False
    for region in small_regions_geometries:
        bounds = region['bounds']
        if (bounds[0] <= candidate_coord[0, 0] <= bounds[1] and
            bounds[2] <= candidate_coord[0, 1] <= bounds[3]):
            is_in_small_region = True
            break
    if not is_in_small_region:
        coords_large_list.append(candidate_coord)
        accepted_seeds_count += 1

coords_large = np.vstack(coords_large_list) if coords_large_list else np.empty((0,3))

# -- Merge all seed points and create type list --
num_large = len(coords_large)
num_small = len(coords_small)
final_seeds_coords = np.vstack([coords_large, coords_small])
grain_types = [1] * num_large + [2] * num_small  # 1: large grains, 2: small grains
total_grains_generated = len(final_seeds_coords)

print(f"Seed generation complete. Large grains: {len(coords_large)}, Small grains: {len(coords_small)}, Total: {total_grains_generated}")

# ==============================================================================
# 4. Use DAMASK to generate Voronoi polycrystal model and save
# ==============================================================================
print("Generating Voronoi grid and saving geometry file...")
grid = damask.GeomGrid.from_Voronoi_tessellation(cells, size, final_seeds_coords)
grid.save(f'Polycystal2D_two_phase_dx')