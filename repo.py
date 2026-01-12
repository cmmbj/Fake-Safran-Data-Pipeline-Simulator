from dagster import asset, Definitions, load_assets_from_modules, define_asset_job
import pandas as pd
from sqlalchemy import create_engine
import json

# --- 1. EXTRACTION (Connexion au "SAP") ---
@asset(group_name="extraction")
def raw_sap_data():
    """Récupère les données brutes depuis le SAP simulé."""
    engine = create_engine('sqlite:///sap_mock.db')
    # Dans la vraie vie, ici tu aurais une requête RFC ou SQL complexe
    query = "SELECT * FROM SAP_DATA_MARA"
    df = pd.read_sql(query, engine)
    return df

# --- 2. TRANSFORMATION (Logique métier) ---
@asset(group_name="transformation")
def transformed_parts_data(raw_sap_data: pd.DataFrame):
    """
    Transforme la data pour le Jumeau Numérique.
    Calcul d'un score de fatigue basé sur les cycles.
    """
    df = raw_sap_data.copy()
    
    # Logique métier : Si plus de 1500 cycles, la pièce est "CRITIQUE"
    df['HEALTH_STATUS'] = df['CYCLE_COUNT'].apply(lambda x: 'CRITICAL' if x > 1500 else 'OK')
    
    # Formatage pour ScaleTwin (souvent du JSON imbriqué)
    # On garde que les colonnes utiles
    df_clean = df[['MATERIAL_ID', 'PART_NAME', 'HEALTH_STATUS', 'CYCLE_COUNT']]
    return df_clean

# --- 3. INJECTION (Vers le "ScaleTwin") ---
@asset(group_name="loading")
def push_to_scaletwin(transformed_parts_data: pd.DataFrame):
    """
    Simule l'envoi API vers ScaleTwin.
    Sauvegarde un JSON que le visualiseur lira.
    """
    output_path = "scaletwin_input.json"
    
    # Simulation de l'payload JSON
    payload = transformed_parts_data.to_dict(orient='records')
    
    with open(output_path, 'w') as f:
        json.dump(payload, f, indent=4)
        
    return output_path

# --- DÉFINITIONS DAGSTER ---
defs = Definitions(
    assets=[raw_sap_data, transformed_parts_data, push_to_scaletwin]
)