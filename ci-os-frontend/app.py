import streamlit as st
import requests
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="CI-OS Deep Interview", page_icon="🎬", layout="wide")

API_URL = "http://localhost:8000/api/v1/journeys/build"

st.title("🧠 CI-OS: Psycho-Cinematic Intelligence")

tab1, tab2 = st.tabs(["💬 Deep Interview Agent", "📊 Psycho-Aesthetic Habitus"])

with st.sidebar:
    st.header("⚙️ Simulation Settings")
    st.markdown("Adjust parameters to test the Multi-Agent CDC routing logic.")
    stress_index = st.slider("Detected Stress Index (CDC Override Threshold: 0.6)", 0.0, 1.0, 0.4, 0.05)
    st.markdown("---")
    if st.button("Reset Session"):
        st.session_state.messages = []
        st.experimental_rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- TAB 1: Chat Interface ---
with tab1:
    st.markdown("### The Deep Interview")
    st.markdown("Talk to me about your current state of mind, your anxieties, or your philosophical deadlocks.")
    
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("What is occupying your mind today?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing Cognitive State & Multi-Turn Context..."):
                payload = {
                    "user_id": "usr_local_test",
                    "messages": [m["content"] for m in st.session_state.messages if m["role"] == "user"],
                    "context": {
                        "detected_stress_index": stress_index,
                        "trigger": "User Dialogue Interaction",
                        "edge_mode_active": True
                    },
                    "philosophical_lens": "DYNAMIC_INTERVIEW",
                    "journey_parameters": {
                        "total_steps": 3,
                        "prioritize_global_south": True
                    }
                }
                
                try:
                    response = requests.post(API_URL, json=payload)
                    if response.status_code == 200:
                        data = response.json()
                        
                        if len(data["routing_path"]) == 0:
                            # Socratic memory asked a question
                            st.write(data["strategic_narrative"])
                        else:
                            st.markdown("### 🎬 NARRATIVE ROUTING GENERATED")
                            st.write(data["strategic_narrative"])
                            st.markdown("#### The Cinematic Path:")
                            for step in data["routing_path"]:
                                st.info(f"**Step {step['step']}: {step['title']}**\n\n*Phase:* {step['phase']}\n\n*Reasoning:* {step['vector_reasoning']}")
                        
                        st.session_state.messages.append({"role": "assistant", "content": data["strategic_narrative"]})
                    else:
                        st.error(f"Error from CI-OS Backend: {response.text}")
                except Exception as e:
                    st.error(f"Backend is offline. Error details: {e}")

# --- TAB 2: Habitus Dashboard ---
with tab2:
    st.markdown("### 📊 Habitus & Cognitive Dissonance Dashboard")
    st.markdown("Visualizing the structural alignment between your *declared intellectual values* and *actual consumption*.")
    
    col1, col2 = st.columns(2)
    v_dec = [0.9, 0.8, 0.1, 0.2, 0.95]
    if stress_index > 0.6:
        v_act = [0.1, 0.15, 0.85, 0.9, 0.05]
    else:
        v_act = [0.85, 0.75, 0.2, 0.1, 0.9]
        
    cdc_sim = 1.0 - (np.dot(v_dec, v_act) / (np.linalg.norm(v_dec) * np.linalg.norm(v_act)))
        
    with col1:
        st.subheader("Cognitive Dissonance Coefficient (CDC)")
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = cdc_sim,
            title = {'text': "CDC Score"},
            gauge = {
                'axis': {'range': [0, 1]},
                'bar': {'color': "darkred" if cdc_sim > 0.6 else "darkgreen"},
                'steps': [
                    {'range': [0, 0.6], 'color': "rgba(144, 238, 144, 0.3)"},
                    {'range': [0.6, 1], 'color': "rgba(240, 128, 128, 0.3)"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 0.6
                }
            }
        ))
        st.plotly_chart(fig_gauge, use_container_width=True)
            
    with col2:
        st.subheader("Psycho-Aesthetic Vector Alignment")
        categories = ['Existential Depth', 'Political Economy', 'Kinetic Action', 'Escapism', 'Cathartic Release']
        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(r=v_dec, theta=categories, fill='toself', name='Declared Taste', line_color='blue'))
        fig_radar.add_trace(go.Scatterpolar(r=v_act, theta=categories, fill='toself', name='Actual Consumption', line_color='red'))
        fig_radar.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 1])), showlegend=True)
        st.plotly_chart(fig_radar, use_container_width=True)
