import streamlit as st
import pandas as pd
import json

st.title("✈️ ScaleTwin Simulator (Safran Demo)")

try:
    with open('scaletwin_input.json', 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data)
    
    # Métriques clés
    col1, col2 = st.columns(2)
    col1.metric("Total Pièces", len(df))
    col2.metric("Pièces Critiques", len(df[df['HEALTH_STATUS'] == 'CRITICAL']))
    
    st.subheader("Visualisation 3D (Simulée)")
    # Ici, ScaleTwin afficherait le modèle 3D. 
    # Nous affichons une table colorée pour l'exercice.
    
    def color_critical(val):
        color = 'red' if val == 'CRITICAL' else 'green'
        return f'background-color: {color}'

    st.dataframe(df.style.applymap(color_critical, subset=['HEALTH_STATUS']))

except FileNotFoundError:
    st.warning("En attente des données de Dagster...")