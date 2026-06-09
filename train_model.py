import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os

def train():
    # Path to your Kaggle file
    file_path = 'archive/campus_sustainability_dataset.csv'
    
    if not os.path.exists(file_path):
        print("Error: archive/campus_sustainability_dataset.csv not found!")
        return

    df = pd.read_csv(file_path)

    # Encoding Categorical Data
    encoders = {}
    cat_cols = ['Food_Type', 'Transportation_Mode']
    for col in cat_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    # Creating Target Labels (Low, Medium, High)
    df['Level'] = pd.cut(df['Carbon_Emissions_kgCO2'], 
                        bins=[0, 200, 450, 3000], 
                        labels=['Low', 'Medium', 'High'])

    # Training
    features = ['Energy_Usage_kWh_per_Month', 'Food_Type', 'Transportation_Mode', 'Water_Usage_Liters_per_Day']
    X = df[features]
    y = df['Level']

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)

    # Save to main folder
    joblib.dump(model, 'carbon_model.pkl')
    joblib.dump(encoders, 'encoders.pkl')
    print("✅ Model & Encoders saved successfully!")

if __name__ == "__main__":
    train()