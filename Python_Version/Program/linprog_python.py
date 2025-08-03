from scipy.optimize import linprog
import numpy as np

def linprog_python(f, A_ub=None, b_ub=None, A_eq=None, b_eq=None):
    """
    Résout un problème de programmation linéaire :
    min f^T x
    s.t. A_ub x <= b_ub
         A_eq x  = b_eq
         x >= 0

    Paramètres :
    - f      : fonction objectif (1D array)
    - A_ub   : matrice des contraintes inégalités (2D array ou None)
    - b_ub   : second membre des inégalités (1D array ou None)
    - A_eq   : matrice des contraintes égalités (2D array ou None)
    - b_eq   : second membre des égalités (1D array ou None)

    Retour :
    - x      : solution (1D array), ou None si échec
    """

    f = np.array(f).flatten()

    # Convertir les autres entrées en np.array si elles existent
    # Handle sparse matrices by converting to dense arrays
    if A_ub is not None:
        if hasattr(A_ub, 'toarray'):
            A_ub = A_ub.toarray()
        else:
            A_ub = np.array(A_ub)
    
    b_ub = np.array(b_ub).flatten() if b_ub is not None else None
    
    if A_eq is not None:
        if hasattr(A_eq, 'toarray'):
            A_eq = A_eq.toarray()
        else:
            A_eq = np.array(A_eq)
    
    b_eq = np.array(b_eq).flatten() if b_eq is not None else None

    # bornes par défaut : x_i >= 0
    bounds = [(0, None)] * len(f)

    # résolution
    res = linprog(
        c=f,
        A_ub=A_ub,
        b_ub=b_ub,
        A_eq=A_eq,
        b_eq=b_eq,
        bounds=bounds,
        method='highs'
    )

    if res.success:
        return res.x
    else:
        print(f"⚠️ linprog a échoué : {res.message}")
        return None 