import damask
import pandas as pd

# === Define output file ===
OutputFile = 'Polycystal2D_30_load_material.hdf5'
result = damask.Result(OutputFile)

# === View last increment without homogenization ===
result = result.view(increments=-1)
result = result.view(homogenizations=False)

# === Create DataFrame with stress and strain ===
df = pd.DataFrame({
    'sigma': result.get('F')[:, 0, 0],
    'epsilon': result.get('epsilon_V^0.0(F)')[:, 0, 0]
})

# === Create hexbin plot ===
ax = df.plot.hexbin(x='epsilon', y='sigma', gridsize=20, cmap=damask.Colormap.from_predefined('strain'))

# === Save figure ===
ax.figure.savefig("e_vs_s.png", dpi=300, bbox_inches='tight')