import numpy as np
from pathlib import Path

def mesh_reader():
    """
    Transcription exacte du mesh_reader.m MATLAB
    """
    # Importation des arêtes depuis le fichier
    edge_file = Path(__file__).resolve().parent.parent.parent / "Matlab_Version" / "Mesh" / "Edge_square.1_1"
    print(f"Loading edge file: {edge_file}")
    try:
        edge_data = np.loadtxt(edge_file, comments='#', skiprows=18)
        print("Edge data loaded successfully")
    except UnicodeDecodeError:
        print("Trying with latin-1 encoding...")
        edge_data = np.loadtxt(edge_file, comments='#', skiprows=18, encoding='latin-1')
        print("Edge data loaded with latin-1 encoding")

    # Importation des centres des triangles
    center_file = Path(__file__).resolve().parent.parent.parent / "Matlab_Version" / "Mesh" / "Center_square.1_1"
    print(f"Loading center file: {center_file}")
    try:
        center_data = np.loadtxt(center_file, comments='#', skiprows=18)
        print("Center data loaded successfully")
    except UnicodeDecodeError:
        print("Trying with latin-1 encoding...")
        center_data = np.loadtxt(center_file, comments='#', skiprows=18, encoding='latin-1')
        print("Center data loaded with latin-1 encoding")

    # Importation des sommets (nœuds)
    node_file = Path(__file__).resolve().parent.parent.parent / "Matlab_Version" / "Mesh" / "Node_square.1_1"
    print(f"Loading node file: {node_file}")
    try:
        node_data = np.loadtxt(node_file, comments='#', skiprows=18)
        print("Node data loaded successfully")
    except UnicodeDecodeError:
        print("Trying with latin-1 encoding...")
        node_data = np.loadtxt(node_file, comments='#', skiprows=18, encoding='latin-1')
        print("Node data loaded with latin-1 encoding")
    
    # Construction de la matrice des sommets des elements
    a = edge_data
    c = center_data

    # Construction de ele_sommets (transcription exacte du code MATLAB)
    print("Building ele_sommets...")
    b = []
    # Optimisation: créer un dictionnaire pour éviter la boucle O(n²)
    ele_edges = {}
    for j in range(len(a)):
        k = int(a[j, 2])  # K
        l = int(a[j, 3])  # L
        if k not in ele_edges:
            ele_edges[k] = []
        if l not in ele_edges:
            ele_edges[l] = []
        ele_edges[k].append(j)
        ele_edges[l].append(j)
    
    for i in range(len(c)):
        v = []
        if i + 1 in ele_edges:  # MATLAB 1-based indexing
            for j in ele_edges[i + 1]:
                v.extend([a[j, 0], a[j, 1]])
        # Supprime doublons en gardant l'ordre (équivalent à unique(v, 'stable'))
        v_unique = list(dict.fromkeys(v))
        b.append(v_unique)
    print("ele_sommets built successfully")

    l = "mesh square 1"

    # Construction de la structure de données du maillage (équivalent MATLAB struct)
    class Mesh:
        def __init__(self):
            self.nom = l
            self.edge = edge_data
            self.centre = center_data
            self.node = node_data
            self.nb_ele = center_data.shape[0]
            self.nb_edge = edge_data.shape[0]
            self.nb_node = node_data.shape[0]
            self.ele_sommets = b
            
            # Indices pour les colonnes dans les tableaux d'arêtes (MATLAB 1-based)
            self.X = 1
            self.Y = 2
            self.DEB = 1
            self.FIN = 2
            self.K = 3
            self.L = 4
            self.MES = 5
            self.DKsigma = 6
            self.DLsigma = 7
            self.DKL = 8
            self.MES_K_DEB = 9
            self.MES_K_FIN = 10
            self.MES_L_DEB = 11
            self.MES_L_FIN = 12
            self.N_KL_X = 13
            self.N_KL_Y = 14
            self.NS_DEBFIN_X = 15
            self.NS_DEBFIN_Y = 16
            self.LABEL = 17

    return Mesh() 