import pandas as pd
import streamlit as st



st.title("ANASAYFA")
st.set_page_config(layout="wide")

st.title("Sidebar'dan CSV Yükleme")

uploaded_file = st.sidebar.file_uploader("Bir CSV dosyası yükleyin", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    if "1 Yıl (%)" in df.columns:
        df = df.sort_values("1 Yıl (%)", ascending=False)
        st.session_state['df'] = df



    st.write("📊 İlk 10 Satır:")
    st.dataframe(df.head(10), use_container_width=True)  # geniş tablo
else:
    st.info("📂 Lütfen sol taraftan bir CSV dosyası yükleyin.")

    df2 = pd.read_html(
        'https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Tuketici+Fiyatlari')[
        0]


    tufe_degerleri = {}
    for i in range(6):
        value = df2.iloc[i]['TÜFE (Aylık % Değişim)']
        tufe_degerleri[f"ay{i + 1}"] = value
        st.session_state['tufe_degerleri'] = tufe_degerleri


    toplam = 1
    yillik = df2.iloc[0]['TÜFE (Yıllık % Değişim)']
    st.session_state['yillik'] = yillik


    for i in range(6):
        toplam *= 1 + ((df2.iloc[i]['TÜFE (Aylık % Değişim)']) / 100)
        altiaylik = (toplam - 1) * 100
        st.session_state['altiaylik'] = altiaylik


    toplam = 1
    for i in range(3):
        toplam *= 1 + ((df2.iloc[i]['TÜFE (Aylık % Değişim)']) / 100)
        ucaylik = (toplam - 1) * 100
        st.session_state['ucaylik'] = ucaylik



