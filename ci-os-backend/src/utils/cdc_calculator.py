import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from typing import List

def calculate_cdc(v_declared: List[float], v_actual: List[float]) -> float:
    """
    Computes the Cognitive Dissonance Coefficient (CDC).
    Formula: CDC = 1 - (V_declared · V_actual) / (||V_declared|| * ||V_actual||)
    """
    v_dec_2d = np.array(v_declared).reshape(1, -1)
    v_act_2d = np.array(v_actual).reshape(1, -1)
    
    similarity = cosine_similarity(v_dec_2d, v_act_2d)[0][0]
    return float(1.0 - similarity)
