import streamlit as st
import pandas as pd
from src.itp_log_pearson import izracunaj_itp,nacrtaj_itp

st.title("ITP krivulje - Log-Pearson III")

st.write("Učitaj Excel datoteku s godišnjim maksimumima.")

file=st.file_uploader("Učitaj Excel",type=["xlsx"])

if file is not None:

    df=pd.read_excel(file)

    st.subheader("Učitani podaci")
    st.dataframe(df)

    if st.button("Izračunaj ITP"):

        df_DTP,df_ITP=izracunaj_itp(df)

        st.subheader("DTP tablica (mm)")
        st.dataframe(df_DTP)

        st.subheader("ITP tablica (mm/h)")
        st.dataframe(df_ITP)

        fig=nacrtaj_itp(df_ITP)

        st.pyplot(fig)
