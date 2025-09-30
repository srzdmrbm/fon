import pandas as pd
import streamlit as st

df2=pd.read_html('https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Tuketici+Fiyatlari')[0]

df2
tufe_degerleri = {}
for i in range(6):
    value = df2.iloc[i]['TÜFE (Aylık % Değişim)']
    tufe_degerleri[f"ay{i+1}"] = value
    st.session_state['tufe_degerleri'] = tufe_degerleri
for i in range(6):
    st.write(f"{i+1}.AY TÜFE DEĞERİ: {tufe_degerleri[f'ay{i+1}']}")

toplam = 1
yillik=df2.iloc[0]['TÜFE (Yıllık % Değişim)']
st.session_state['yillik'] = yillik

st.write(f"TÜFE KÜMÜLATİF(1 YIL):  {yillik}")
for i in range(6):
    toplam *= 1+((df2.iloc[i]['TÜFE (Aylık % Değişim)'])/100)
    altiaylik=(toplam-1)*100
    st.session_state['altiaylik'] = altiaylik

st.write(f"TÜFE KÜMÜLATİF(6 AY): {int(altiaylik)}")
toplam=1
for i in range(3):
    toplam *= 1+((df2.iloc[i]['TÜFE (Aylık % Değişim)'])/100)
    ucaylik=(toplam-1)*100
    st.session_state['ucaylik'] = ucaylik

st.write(f"TÜFE KÜMÜLATİF(3 AY): {int(ucaylik)}")
