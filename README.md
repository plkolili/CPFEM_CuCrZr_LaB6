---
words:
  2026-04-13: 346
---
# DAMASK 3 Crystal Plasticity Workflow

This repository contains the complete simulation workflow for Crystal Plasticity Finite Element Method (CPFEM) simulations using DAMASK 3, as supplementary material for the associated research paper.

## Overview

This workflow covers two main simulation approaches:
1.  **Synthetic RVE Generation** - Voronoi tessellation based polycrystals with random orientations
2.  **Experimental EBSD based RVE** - Representative Volume Elements reconstructed from real EBSD measurements

## Requirements

- DAMASK >= 3.0.0
- Python >= 3.8
- NumPy
- Matplotlib
- Pandas
- H5Py
- Dream3D >= 6.5
- MTEX >= 5.8

## Workflow Structure

```
├── README.md
├── configs/
│   └── load.yaml
│    └── load.yaml
├── scripts/
│   ├── random_rve/
│   │   ├── 01_single_phase_voronoi.py
│   │   ├── 02_bimodal_grain_size.py
│   │   └── 03_generate_material.py
│   ├── ebsd_processing/
│   │   ├── dream3d_pipeline.json
│   │   ├── mtex_ebsd_analysis.m
│   │   └── ebsd_to_damask.py
│   └── post_processing/
│       ├── export_vtk.py
│       ├── fix_hdf5_results.py
│       ├── stress_strain_curve.py
│       ├── orientation_export.py
│       ├── mtex_pole_figures.m
│       └── heterogeneity_plot.py
└── examples/
```

## Running Simulations

### 1. Synthetic Random Orientation RVE

```bash
# Generate geometry
python scripts/random_rve/01_single_phase_voronoi.py

# Generate material configuration
python scripts/random_rve/03_generate_material.py

# Run DAMASK simulation
OMP_NUM_THREADS=8 DAMASK_grid --geom Polycystal2D_30.vti --load configs/load.yaml --material material.yaml
```

### 2. EBSD based RVE

1.  Process EBSD data with MTEX
2.  Run Dream3D pipeline
3.  Export to DAMASK format
4.  Run simulation as above

## Post Processing

All post processing scripts are located in `scripts/post_processing/`

## Citation

If you use this workflow in your research, please cite:

## License

This work is licensed under the MIT License.