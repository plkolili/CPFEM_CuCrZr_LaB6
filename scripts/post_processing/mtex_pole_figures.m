% Specify Crystal and Specimen Symmetries
clc, clear, close all

% Crystal symmetry
CS = crystalSymmetry('m-3m', [3.615 3.615 3.615], 'mineral', 'Cu', 'color', 'light blue');

% Specimen symmetry
SS = specimenSymmetry('1');

% Load orientation data
fname = 'euler_last_mtex.txt';  % or .ang/.crc

% Define kernel
psi = deLaValleePoussinKernel('halfwidth', 5*degree);

% Create ODF from data
odf = ODF.load(fname, CS, SS, 'density', 'kernel', psi, 'resolution', 5*degree, ...
    'interface', 'generic', ...
    'ColumnNames', {'phi1' 'Phi' 'phi2'}, 'Bunge');

% Rotate ODF by 90 degrees - choose one rotation method

% Method 1: Rotate around X-axis by 90°
odf = rotate(odf, rotation.byEuler(180*degree, 0*degree, 0*degree));

% Method 2: Rotate around Y-axis by 90°
% odf = rotate(odf, rotation.byEuler(0*degree, 180*degree, 0*degree));

% Method 3: Rotate around Z-axis by 90°
% odf = rotate(odf, rotation.byEuler(0*degree, 0*degree, -90*degree));

% Method 4: Custom rotation axis and angle (e.g., around [1,1,1] axis by 90°)
% odf = rotate(odf, rotation.byAxisAngle(vector3d(1,1,1), 90*degree));

% Plot pole figures
plotPDF(odf, Miller({1,0,0},{1,1,0},{1,1,1}, CS), 'figSize', 'medium', 'contourf', 'antipodal');
mtexColorbar;