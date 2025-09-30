import pandas as pd
import streamlit as st

# Örnek veri kontrolü
if 'df' not in st.session_state or st.session_state['df'].empty:
    st.warning("Henüz veri yüklenmedi.")
    st.stop()

df = st.session_state['df']

# Kullanıcının filtreleme operatörlerini ve eşik değerlerini seçmesi
filtreler = {}
for col in ["1 Ay (%)","3 Ay (%)","6 Ay (%)","1 Yıl (%)","3 Yıl (%)"]:
    if col in df.columns:
        st.write(f"--- {col} ---")
        operatör = st.selectbox(f"{col} için operatör seçin", options=[">", "<", "="], key=f"op_{col}")
        deger = st.number_input(f"{col} için eşik değer girin", value=0.0, key=f"val_{col}")
        filtreler[col] = (operatör, deger)

# Fon türü filtreleme
fon_turu = st.selectbox("Şemsiye Fon Türü", df["Şemsiye Fon Türü"].unique())

# Sütunları temizle ve sayıya çevir
for col in ["3 Yıl (%)","1 Yıl (%)","6 Ay (%)","3 Ay (%)","1 Ay (%)"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", ".").str.replace("%", ""), errors="coerce")

# Filtreleme
df_filtreli = df.copy()
for col, (op, val) in filtreler.items():
    if op == ">":
        df_filtreli = df_filtreli[df_filtreli[col] > val]
    elif op == "<":
        df_filtreli = df_filtreli[df_filtreli[col] < val]
    elif op == "=":
        df_filtreli = df_filtreli[df_filtreli[col] == val]

df_filtreli = df_filtreli[df_filtreli["Şemsiye Fon Türü"] == fon_turu]

# Sonuçları göster
st.write(df_filtreli.shape[0], "kayıt bulundu")
st.dataframe(df_filtreli.sort_values("1 Ay (%)", ascending=False))
