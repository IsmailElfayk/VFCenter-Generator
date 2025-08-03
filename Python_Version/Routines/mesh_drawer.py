import matplotlib.pyplot as plt

def mesh_drawer(m, show_indices=True):
    """
    Affiche le maillage contenu dans la structure m.
    Transcription exacte du mesh_drawer.m MATLAB
    
    Paramètres :
    - m : objet de type Mesh avec attributs `.edge`, `.node`, `.centre`, `.nb_edge`, `.nb_ele`, etc.
    - show_indices : bool, si True alors affiche les indices des arêtes et des triangles.
    """
    plt.figure()
    plt.gca().set_aspect('equal')
    plt.xlabel('x')
    plt.ylabel('y')

    for i in range(m.nb_edge):
        edge_DEB = int(m.edge[i, m.DEB-1])  # MATLAB 1-based indexing
        edge_FIN = int(m.edge[i, m.FIN-1])  # MATLAB 1-based indexing

        # Convertir les indices 1-based vers 0-based pour accéder aux nœuds
        DEB_idx = edge_DEB - 1
        FIN_idx = edge_FIN - 1

        XD, YD = m.node[DEB_idx]
        XF, YF = m.node[FIN_idx]

        # Tracer l'arête en bleu
        plt.plot([XD, XF], [YD, YF], 'b-')

        # Tracer le segment entre les centres des triangles si l'arête est interne
        if m.edge[i, m.L-1] > 0:  # MATLAB 1-based indexing
            K = int(m.edge[i, m.K-1]) - 1  # Convert 1-based to 0-based indexing
            L = int(m.edge[i, m.L-1]) - 1  # Convert 1-based to 0-based indexing
            XCK, YCK = m.centre[K]
            XCL, YCL = m.centre[L]
            plt.plot([XCK, XCL], [YCK, YCL], 'y-')

        if show_indices:
            # Affichage du numéro de l'arête au milieu
            xm = (XD + XF) / 2
            ym = (YD + YF) / 2
            plt.text(xm, ym, str(i + 1), fontsize=8)

    if show_indices:
        # Affichage des indices des centres des triangles
        for i in range(m.nb_ele):
            x, y = m.centre[i]
            plt.text(x, y, str(i + 1), fontsize=8)

    plt.title('Mesh Display')
    plt.show() 