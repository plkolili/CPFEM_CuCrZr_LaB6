import damask
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# === Define output file ===
OutputFile = 'Polycystal2D_25_load_material_homo.hdf5'
res = damask.Result(OutputFile)

# === Extract stress and strain data ===
sigma = [np.average(s) for s in res.get('sigma_vM').values()]
epsilon = [np.average(e) for e in res.get('epsilon_V^0.0(F)_vM').values()]

# === Save to CSV ===
pd.DataFrame({'epsilon': epsilon, 'sigma': sigma}).to_csv('stress_strain.csv', index=False)

# === Plot stress-strain curve ===
plt.plot(epsilon, sigma)
plt.xlabel("Strain ε")
plt.ylabel("Stress σ (MPa)")
plt.grid(True)
plt.savefig("stress_strain.png", dpi=300, bbox_inches='tight')