import numpy as np
import os
import sys

# Ajouter les chemins vers les fonctions
sys.path.append('Functions')
sys.path.append('../Routines')

# Importer les fonctions
from mesh_reader import mesh_reader
from orth_matrix import orth_matrix
from mem_matrix import mem_matrix
from linprog_python import linprog_python
from mesh_drawer import mesh_drawer
from matrix2str import matrix2str

# Chargement du maillage
print("Loading mesh...")
m = mesh_reader()
print(f"Mesh loaded: {m.nb_ele} elements, {m.nb_edge} edges, {m.nb_node} nodes")

# Construction des matrices
print("Building orth_matrix...")
A = orth_matrix(m)
print(f"Orthogonal matrix A: {A.shape}")

print("Building mem_matrix...")
B, b = mem_matrix(m)
print(f"Memory matrix B: {B.shape}, b: {b.shape}")

# Résolution du système
n = B.shape[1]   # nombre de variables
f = np.zeros(n)   # minimiser 0, juste pour faisabilité

beq = np.zeros(A.shape[0])  # si A x = 0
eps = 0.01
b_eps = b - eps

print('Resolving System ...')

# Résolution par programmation linéaire
x = linprog_python(f, B, b-eps, A, beq)

if x is None:
    print("❌ Le problème de programmation linéaire n'a pas de solution (infeasible)")
    print("Cela peut être dû à des contraintes trop strictes ou à un maillage trop complexe.")
    exit(1)

print('Solution x =')
print(x)

# Reconstruction du tableau des centres
n = len(x)
C = np.column_stack((x[:n//2], x[n//2:]))
m.centre = C

# Visualisation du maillage
mesh_drawer(m, show_indices=False)

# Sauvegarde dans un fichier texte
center_path = os.path.join("..", "Mesh", "New_Center")
with open(center_path, 'w') as fid:
    fid.write("Centers:\n")
    fid.write(matrix2str(C)) 