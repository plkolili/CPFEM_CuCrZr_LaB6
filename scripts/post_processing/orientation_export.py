import numpy as np
import damask

# === Define input file ===
filename = 'Cu1_Geom_load_material.hdf5'

# === Load results ===
res = damask.Result(filename)
res0 = res.view(increments=0, homogenizations=False)

# === Extract initial orientations ===
quat0 = res0.get('O')
ori0 = damask.Orientation.from_quaternion(q=quat0, lattice='cF')
euler0 = ori0.as_Euler_angles(degrees=True)  # MTEX needs degrees

mtex0 = np.column_stack([euler0, np.ones(len(euler0)), np.ones(len(euler0), dtype=int)])
np.savetxt("euler0_mtex.txt", mtex0, fmt="%.6f",
           header="phi1  Phi  phi2  weight  phase", comments="")

print("✅ Exported euler0_mtex.txt (initial state)")

# === Extract final orientations ===
res_last = res.view(increments=-1, homogenizations=False)

quat_last = res_last.get('O')
ori_last = damask.Orientation.from_quaternion(q=quat_last, lattice='cF')
euler_last = ori_last.as_Euler_angles(degrees=True)

mtex_last = np.column_stack([euler_last, np.ones(len(euler_last)), np.ones(len(euler_last), dtype=int)])
np.savetxt("euler_last_mtex.txt", mtex_last, fmt="%.6f",
           header="phi1  Phi  phi2  weight  phase", comments="")

print("✅ Exported euler_last_mtex.txt (final state)")