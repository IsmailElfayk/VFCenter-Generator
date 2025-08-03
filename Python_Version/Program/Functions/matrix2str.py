import numpy as np

def matrix2str(M):
    """
    Convert a numpy matrix to a formatted string representation.
    Transcription exacte du matrix2str.m MATLAB
    """
    m, n = M.shape
    result = ''
    fmt = ' {:.5e}'  # 5 digits in scientific notation, space before number
    
    for i in range(m):
        for j in range(n):
            result += fmt.format(M[i, j])
        result += '\n'
    
    return result 