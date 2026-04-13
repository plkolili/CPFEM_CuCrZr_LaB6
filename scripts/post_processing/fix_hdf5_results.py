import damask
import h5py

# === Define output file ===
OutputFile = 'Polycystal2D_20_load_material_homo_20.hdf5'

def delete_datasets_recursive(h5obj, targets):
    """Recursively delete specified datasets in HDF5 file"""
    to_delete = []
    for key, item in h5obj.items():
        if isinstance(item, h5py.Dataset) and key in targets:
            to_delete.append(key)
        elif isinstance(item, h5py.Group):
            delete_datasets_recursive(item, targets)
    for key in to_delete:
        print(f"Deleting dataset: {h5obj.name}/{key}")
        del h5obj[key]

# === Delete existing datasets ===
targets = ['sigma', 'epsilon_V^0.0(F)', 'sigma_vM', 'epsilon_V^0.0(F)_vM']
with h5py.File(OutputFile, 'a') as f:
    delete_datasets_recursive(f, targets)

# === Re-add data ===
res = damask.Result(OutputFile)
res.add_stress_Cauchy()
res.add_strain()
res.add_equivalent_Mises('sigma')
res.add_equivalent_Mises('epsilon_V^0.0(F)')

res.export_VTK()
print("✅ Dataset reconstruction complete.")