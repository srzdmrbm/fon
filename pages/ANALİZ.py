import pandas as pd
import streamlit as st




# df yoksa boş DataFrame ata
if 'df' not in st.session_state:
    st.session_state['df'] = pd.DataFrame()

# Diğer anahtarlar için varsayılan değer atama
st.session_state.setdefault('ucaylik', 0)
st.session_state.setdefault('altiaylik', 0)
st.session_state.setdefault('yillik', 0)
st.session_state.setdefault('tufe_degerleri', {f'ay{i+1}': 0 for i in range(6)})

# Değişkenleri al
df = st.session_state['df']
ucaylik = st.session_state['ucaylik']
altiaylik = st.session_state['altiaylik']
yillik = st.session_state['yillik']
tufe_degerleri = st.session_state['tufe_degerleri']

df["3 Yıl (%)"] = df["3 Yıl (%)"].astype(str).str.replace(",", ".", regex=False).str.replace("%", "", regex=False)
df["1 Yıl (%)"] = df["1 Yıl (%)"].astype(str).str.replace(",", ".", regex=False).str.replace("%", "", regex=False)
df["6 Ay (%)"] = df["6 Ay (%)"].astype(str).str.replace(",", ".", regex=False).str.replace("%", "", regex=False)
df["3 Ay (%)"] = df["3 Ay (%)"].astype(str).str.replace(",", ".", regex=False).str.replace("%", "", regex=False)
df["1 Ay (%)"] = df["1 Ay (%)"].astype(str).str.replace(",", ".", regex=False).str.replace("%", "", regex=False)

# Sayıya çevir
df["3 Yıl (%)"] = pd.to_numeric(df["3 Yıl (%)"], errors="coerce")
df["1 Yıl (%)"] = pd.to_numeric(df["1 Yıl (%)"], errors="coerce")
df["6 Ay (%)"] = pd.to_numeric(df["6 Ay (%)"], errors="coerce")
df["3 Ay (%)"] = pd.to_numeric(df["3 Ay (%)"], errors="coerce")
df["1 Ay (%)"] = pd.to_numeric(df["1 Ay (%)"], errors="coerce")

# Şartlı filtreleme
df3 = df[

    (df["1 Yıl (%)"] > yillik) &
    (df["6 Ay (%)"] > altiaylik) &
    (df["3 Ay (%)"] > ucaylik)&
    (df["1 Ay (%)"] > tufe_degerleri[f'ay{1}'])&
    (df["Şemsiye Fon Türü"] == "Hisse Senedi Şemsiye Fonu")]


st.write(df3.shape[0], "kayıt bulundu")
df_sorted = df3.sort_values("1 Ay (%)", ascending=False)
df_sorted