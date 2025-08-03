import numpy as np
from scipy.sparse import csr_matrix

def orth_matrix(m):
    """
    Transcription exacte du orth_matrix.m MATLAB avec matrices creuses
    """
    edgeM = m.edge
    internEdgeIndex = []
    
    # Déterminer les arêtes internes
    for i in range(edgeM.shape[0]):
        if edgeM[i, m.LABEL-1] == 0:  # MATLAB 1-based indexing
            internEdgeIndex.append(i)
    
    N = m.nb_ele
    print(f"Building sparse matrix A: {len(internEdgeIndex)} rows x {N * 2} columns")
    
    # Utiliser des matrices creuses pour économiser la mémoire
    rows = []
    cols = []
    data = []
    
    for i in range(len(internEdgeIndex)):
        edgeIndex = internEdgeIndex[i]
        K = int(edgeM[edgeIndex, m.K-1])  # MATLAB 1-based indexing
        L = int(edgeM[edgeIndex, m.L-1])  # MATLAB 1-based indexing
        DEB = int(edgeM[edgeIndex, m.DEB-1])  # MATLAB 1-based indexing
        FIN = int(edgeM[edgeIndex, m.FIN-1])  # MATLAB 1-based indexing
        
        # Convertir les indices 1-based vers 0-based pour accéder aux nœuds
        DEB_idx = DEB - 1
        FIN_idx = FIN - 1
        
        # Vérifier que les indices sont valides
        if DEB_idx >= m.nb_node or FIN_idx >= m.nb_node:
            continue  # Ignorer cette arête si les indices sont invalides
        
        if m.node[DEB_idx, 0] != m.node[FIN_idx, 0] and m.node[DEB_idx, 1] != m.node[FIN_idx, 1]:
            a = (m.node[DEB_idx, 1] - m.node[FIN_idx, 1]) / (m.node[DEB_idx, 0] - m.node[FIN_idx, 0])
            
            # K + N column
            rows.append(i)
            cols.append(K + N - 1)
            data.append(1)
            # L + N column
            rows.append(i)
            cols.append(L + N - 1)
            data.append(-1)
            # K column
            rows.append(i)
            cols.append(K - 1)
            data.append(1 / a)
            # L column
            rows.append(i)
            cols.append(L - 1)
            data.append(-1 / a)
        else:
            if m.node[DEB_idx, 0] == m.node[FIN_idx, 0]:
                rows.append(i)
                cols.append(K + N - 1)
                data.append(1)
                rows.append(i)
                cols.append(L + N - 1)
                data.append(-1)
            if m.node[DEB_idx, 1] == m.node[FIN_idx, 1]:
                rows.append(i)
                cols.append(K - 1)
                data.append(1)
                rows.append(i)
                cols.append(L - 1)
                data.append(-1)
    
    # Créer la matrice creuse
    max_col = max(cols) if cols else 0
    A = csr_matrix((data, (rows, cols)), shape=(len(internEdgeIndex), max_col + 1))
    print("Sparse matrix A created successfully")
    
    return A 