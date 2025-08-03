import numpy as np
from scipy.sparse import csr_matrix

def mem_matrix(m):
    """
    Transcription exacte du mem_matrix.m MATLAB avec matrices creuses
    """
    edgeM = m.edge
    
    N = m.nb_ele
    print(f"Building sparse matrix B: max {m.nb_ele * 3} rows x {m.nb_ele * 2} columns")
    
    # Utiliser des matrices creuses pour économiser la mémoire
    rows = []
    cols = []
    data = []
    b = []
    
    i = 0
    j = 0
    
    while i < edgeM.shape[0]:
        K = int(edgeM[i, m.K-1])  # MATLAB 1-based indexing
        L = int(edgeM[i, m.L-1])  # MATLAB 1-based indexing
        DEB = int(edgeM[i, m.DEB-1])  # MATLAB 1-based indexing
        FIN = int(edgeM[i, m.FIN-1])  # MATLAB 1-based indexing
        
        # Convertir les indices 1-based vers 0-based pour accéder aux nœuds
        DEB_idx = DEB - 1
        FIN_idx = FIN - 1
        
        # Vérifier que les indices sont valides
        if DEB_idx >= m.nb_node or FIN_idx >= m.nb_node:
            continue  # Ignorer cette arête si les indices sont invalides
        
        if m.node[DEB_idx, 0] != m.node[FIN_idx, 0] and m.node[DEB_idx, 1] != m.node[FIN_idx, 1]:
            a = (m.node[DEB_idx, 1] - m.node[FIN_idx, 1]) / (m.node[DEB_idx, 0] - m.node[FIN_idx, 0])
            b2 = m.node[DEB_idx, 1] - a * m.node[DEB_idx, 0]
            
            # Vérifier que les indices des centres sont valides
            K_idx = K - 1
            L_idx = L - 1
            if K_idx >= m.nb_ele:
                continue  # Ignorer cette arête si l'index du centre K est invalide
            
            if m.centre[K_idx, 1] > m.centre[K_idx, 0] * a + b2:  # MATLAB 1-based indexing
                rows.append(j)
                cols.append(K-1)
                data.append(a)
                rows.append(j)
                cols.append(K+N-1)
                data.append(-1)
                b.append(-b2)
            else:
                rows.append(j)
                cols.append(K-1)
                data.append(-a)
                rows.append(j)
                cols.append(K+N-1)
                data.append(1)
                b.append(b2)
            
            if L > 0:
                # Vérifier que l'index du centre L est valide
                if L_idx >= m.nb_ele:
                    continue  # Ignorer cette arête si l'index du centre L est invalide
                
                j = j + 1
                if m.centre[L_idx, 1] > m.centre[L_idx, 0] * a + b2:  # MATLAB 1-based indexing
                    rows.append(j)
                    cols.append(L-1)
                    data.append(a)
                    rows.append(j)
                    cols.append(L+N-1)
                    data.append(-1)
                    b.append(-b2)
                else:
                    rows.append(j)
                    cols.append(L-1)
                    data.append(-a)
                    rows.append(j)
                    cols.append(L+N-1)
                    data.append(1)
                    b.append(b2)
        else:
            if m.node[DEB_idx, 0] == m.node[FIN_idx, 0]:
                if m.centre[K_idx, 0] > m.node[DEB_idx, 0]:  # MATLAB 1-based indexing
                    rows.append(j)
                    cols.append(K-1)
                    data.append(-1)
                    b.append(-m.node[DEB_idx, 0])
                else:
                    rows.append(j)
                    cols.append(K-1)
                    data.append(1)
                    b.append(m.node[DEB_idx, 0])
                
                if L > 0:
                    # Vérifier que l'index du centre L est valide
                    if L_idx >= m.nb_ele:
                        continue  # Ignorer cette arête si l'index du centre L est invalide
                    
                    j = j + 1
                    if m.centre[L_idx, 0] > m.node[DEB_idx, 0]:  # MATLAB 1-based indexing
                        rows.append(j)
                        cols.append(L-1)
                        data.append(-1)
                        b.append(-m.node[DEB_idx, 0])
                    else:
                        rows.append(j)
                        cols.append(L-1)
                        data.append(1)
                        b.append(m.node[DEB_idx, 0])
            
            if m.node[DEB_idx, 1] == m.node[FIN_idx, 1]:
                if m.centre[K_idx, 1] > m.node[DEB_idx, 1]:  # MATLAB 1-based indexing
                    rows.append(j)
                    cols.append(K+N-1)
                    data.append(-1)
                    b.append(-m.node[DEB_idx, 1])
                else:
                    rows.append(j)
                    cols.append(K+N-1)
                    data.append(1)
                    b.append(m.node[DEB_idx, 1])
                
                if L > 0:
                    # Vérifier que l'index du centre L est valide
                    if L_idx >= m.nb_ele:
                        continue  # Ignorer cette arête si l'index du centre L est invalide
                    
                    j = j + 1
                    if m.centre[L_idx, 1] > m.node[DEB_idx, 1]:  # MATLAB 1-based indexing
                        rows.append(j)
                        cols.append(L+N-1)
                        data.append(-1)
                        b.append(-m.node[DEB_idx, 1])
                    else:
                        rows.append(j)
                        cols.append(L+N-1)
                        data.append(1)
                        b.append(m.node[DEB_idx, 1])
        
        i = i + 1
        j = j + 1
    
    # Créer la matrice creuse
    max_col = max(cols) if cols else 0
    B = csr_matrix((data, (rows, cols)), shape=(j, max_col + 1))
    print(f"Sparse matrix B created successfully: {B.shape}")
    
    return B, np.array(b) 