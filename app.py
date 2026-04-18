import streamlit as st
import pickle
import pandas as pd
import numpy as np

# 1. Yükleme
with open('health_insurance_prediction.pkl', 'rb') as f:
    data = pickle.load(f)

st.title("🏥 Sigorta Tahmin")

# 2. Girişler 
c1, c2 = st.columns(2)
age = c1.number_input("Yaş", 18, 100, 30)
bmi = c1.number_input("BMI", 10.0, 60.0, 25.0)
smoker = c2.selectbox("Sigara", ["Hayır", "Evet"])
sex = c2.selectbox("Cinsiyet", ["Erkek", "Kadın"])
region = st.selectbox("Bölge", ["Güneydoğu", "Güneybatı", "Kuzeydoğu", "Kuzeybatı"])

if st.button("HESAPLA"):
    s = 1 if smoker == "Evet" else 0
    # Tüm özelliklerin (11 adet) tek satırda listelenmesi
    df = pd.DataFrame([[age, bmi, 0, 1 if sex=="Erkek" else 0, s, 
                        1 if region=="Kuzeydoğu" else 0, 1 if region=="Kuzeybatı" else 0, 
                        1 if region=="Güneydoğu" else 0, 1 if region=="Güneybatı" else 0, 
                        bmi*age*(s+1), 1 if (s and bmi>30) else 0]], columns=data['features'])
    
    # Ölçekleme, Tahmin ve Log Geri Çevirme
    res = np.expm1(data['model'].predict(data['scaler'].transform(df))[0])
    st.success(f"Öngörülen Prim: ${res:,.2f}")