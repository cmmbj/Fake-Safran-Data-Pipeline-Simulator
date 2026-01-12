import pandas as pd
from sqlalchemy import create_engine
from faker import Faker
import random

def init_mock_sap_db():
    fake = Faker()
    # On simule 100 pièces aéronautiques
    data = []
    parts = ['Turbine Blade', 'Landing Gear', 'Fuel Pump', 'Avionics Box']
    
    for _ in range(100):
        data.append({
            "MATERIAL_ID": fake.bothify(text='??-####'), # Format SAP classique
            "PART_NAME": random.choice(parts),
            "MANUFACTURE_DATE": fake.date_between(start_date='-5y', end_date='today'),
            "CYCLE_COUNT": random.randint(0, 2000), # Cycles de vol
            "LAST_MAINTENANCE": fake.date_between(start_date='-1y', end_date='today')
        })
    
    # --- CORRECTION ICI ---
    # On utilise le constructeur standard DataFrame
    df = pd.DataFrame(data)
    # ----------------------
    
    # Sauvegarde dans une DB locale "sap_mock.db"
    # echo=False évite d'avoir trop de logs dans le terminal
    engine = create_engine('sqlite:///sap_mock.db')
    df.to_sql('SAP_DATA_MARA', engine, if_exists='replace', index=False)
    print("✅ Mock SAP DB créée avec succès.")

if __name__ == "__main__":
    init_mock_sap_db()