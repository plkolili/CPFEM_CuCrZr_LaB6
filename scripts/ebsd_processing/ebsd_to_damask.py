import damask
import numpy as np

# === Define input file ===
fname = 'Cu.dream3d'

# === Load geometry from DREAM3D ===
gridfile = damask.GeomGrid.load_DREAM3D(fname, feature_IDs='FeatureIds', phases='Phases', Euler_angles='EulerAngles')

# === Save geometry ===
gridfile.save('Cu1_Geom')

# === Create material configuration ===
CM = damask.ConfigMaterial()

# === Load material from DREAM3D ===
CM = CM.load_DREAM3D(fname, grain_data='CellFeatureData',
                      cell_ensemble_data='CellEnsembleData', phases='Phases', Euler_angles='EulerAngles')

# === Define homogenization ===
CM['phase']['1'] = damask.ConfigMaterial.load('phenopowerlaw_Cu.yaml')
CM['homogenization']['direct'] = {'N_constituents': 1, 'mechanical': {'type': 'pass'}}

# === Save material configuration ===
CM.save('material.yaml')