import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def calculate_cdc(v_declared: np.ndarray, v_actual: np.ndarray) -> float:
    """
    Computes the Cognitive Dissonance Coefficient (CDC).
    Formula: CDC = 1 - (V_declared · V_actual) / (||V_declared|| * ||V_actual||)
    """
    # Ensure vectors are 2D arrays for sklearn
    v_dec_2d = v_declared.reshape(1, -1)
    v_act_2d = v_actual.reshape(1, -1)
    
    similarity = cosine_similarity(v_dec_2d, v_act_2d)[0][0]
    cdc = 1.0 - similarity
    return cdc

def run_simulation():
    print("🎬 CI-OS: CDC Automated Stress Test Simulation")
    print("-" * 50)
    
    # 1. Simulate High-End Intellectual Taste (Declared Values)
    # Heavy philosophical tokens, high centroid variance (e.g., Tarkovsky, Bergman)
    watchlist_history = np.array([0.9, 0.8, 0.1, 0.2, 0.95])
    
    # 2. Simulate High-Stress Panic Consumption (Actual Acute-Stress State)
    # Low variance, dense clustering around escapist structures (e.g., Fast & Furious, Sitcoms)
    high_stress_panic_clicks = np.array([0.1, 0.15, 0.85, 0.9, 0.05])
    
    # 3. Simulate Aligned Consumption (Healthy State)
    # The user watches what they declare they like.
    aligned_consumption = np.array([0.85, 0.75, 0.2, 0.1, 0.9])
    
    # Calculate CDCs
    stress_cdc = calculate_cdc(watchlist_history, high_stress_panic_clicks)
    healthy_cdc = calculate_cdc(watchlist_history, aligned_consumption)
    
    print(f"Healthy State CDC: {healthy_cdc:.4f}")
    if healthy_cdc < 0.6:
        print("✅ Status: Aligned. Proceed with standard cognitive & philosophical routing.")
        
    print("\n" + "=" * 50 + "\n")
    
    print(f"High-Stress State CDC: {stress_cdc:.4f}")
    if stress_cdc > 0.6:
        print("🚨 ALERT: CDC Threshold Exceeded (>0.6)!")
        print("🚨 Dynamic Prompt Inversion Triggered.")
        print("➡️  ACTION: Command Therapeutic Experience Design Agent to cease intellectualization.")
        print("➡️  ACTION: Deploy comforting, highly restorative 'cathartic exit routes'.")
    print("-" * 50)

if __name__ == "__main__":
    run_simulation()
