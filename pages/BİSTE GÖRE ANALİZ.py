import yfinance as yf
import streamlit as st
import pandas as pd
from datetime import date, timedelta

st.title("BIST100 Performans & TÜFE Analiz")

# ------------------------
# Tarih aralıkları
# ------------------------
bugun = date.today()
bir_ay_once = bugun - timedelta(days=31)
uc_ay_once = bugun - timedelta(days=91)
alti_ay_once = bugun - timedelta(days=181)
bir_yil_once = bugun - timedelta(days=366)
uc_yil_once = bugun - timedelta(days=1096)

# ------------------------
# BIST100 verisi
# ------------------------
@st.cache_data
def get_bist_data():
    data = {
        "1 Ay": yf.download("XU100.IS", start=bir_ay_once, end=bugun, progress=False),
        "3 Ay": yf.download("XU100.IS", start=uc_ay_once, end=bugun, progress=False),
        "6 Ay": yf.download("XU100.IS", start=alti_ay_once, end=bugun, progress=False),
        "1 Yıl": yf.download("XU100.IS", start=bir_yil_once, end=bugun, progress=False),
        "3 Yıl": yf.download("XU100.IS", start=uc_yil_once, end=bugun, progress=False)
    }
    return data

bist_data = get_bist_data()

def performans(data):
    if data.empty:
        return None
    ilk = float(data['Close'].iloc[0])
    son = float(data['Close'].iloc[-1])
    return ((son - ilk) / ilk) * 100

p1 = performans(bist_data["1 Ay"])
p3 = performans(bist_data["3 Ay"])
p6 = performans(bist_data["6 Ay"])
p12 = performans(bist_data["1 Yıl"])
p36 = performans(bist_data["3 Yıl"])

st.subheader("BIST100 Performansları")
st.write(f"1 Aylık: {p1:.2f}%" if p1 is not None else "1 Aylık veri yok")
st.write(f"3 Aylık: {p3:.2f}%" if p3 is not None else "3 Aylık veri yok")
st.write(f"6 Aylık: {p6:.2f}%" if p6 is not None else "6 Aylık veri yok")
st.write(f"1 Yıllık: {p12:.2f}%" if p12 is not None else "1 Yıllık veri yok")
st.write(f"3 Yıllık: {p36:.2f}%" if p36 is not None else "3 Yıllık veri yok")

st.write("Bugün:", bugun)

# ------------------------
# Session state için TÜFE verileri
# ------------------------

st.session_state.setdefault('ucaylik', 0)
st.session_state.setdefault('altiaylik', 0)
st.session_state.setdefault('yillik', 0)
st.session_state.setdefault('tufe_degerleri', {f'ay{i+1}':0 for i in range(6)})

ucaylik = st.session_state['ucaylik']
altiaylik = st.session_state['altiaylik']
yillik = st.session_state['yillik']
tufe_degerleri = st.session_state['tufe_degerleri']

st.subheader("TÜFE Değerleri")
st.write(f"1 Aylık TÜFE: {tufe_degerleri['ay1']}")
st.write(f"3 Aylık TÜFE: {ucaylik}")
st.write(f"6 Aylık TÜFE: {altiaylik}")
st.write(f"1 Yıllık TÜFE: {yillik}")

df = st.session_state['df']
sütunlar = ["1 Ay (%)","3 Ay (%)","6 Ay (%)","1 Yıl (%)","3 Yıl (%)"]

for col in sütunlar:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col].astype(str)  # string'e çevir
                  .str.replace(",", ".")  # ondalık ayracı düzelt
                  .str.replace("%", ""),  # % işaretini kaldır
            errors="coerce"  # sayıya çevrilemeyenleri NaN yap
        )

# Şartlı filtreleme
df3 = df[
    (df["3 Yıl (%)"] > p36) &
    (df["1 Yıl (%)"] > p12) &
    (df["6 Ay (%)"] > p6) &
    (df["3 Ay (%)"] > p3)&
    (df["1 Ay (%)"] > p1)&
    (df["1 Yıl (%)"] > yillik) &
    (df["6 Ay (%)"] > altiaylik) &
    (df["3 Ay (%)"] > ucaylik)&
    (df["1 Ay (%)"] > tufe_degerleri[f'ay{1}'])&

    (df["Şemsiye Fon Türü"] == "Hisse Senedi Şemsiye Fonu")]


print(df3.shape[0], "kayıt bulundu")
df3
df_sorted = df3.sort_values("1 Ay (%)", ascending=False)
df_sorted