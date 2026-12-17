import streamlit as st
from datetime import date
import json, os
import pandas as pd

SHEET_ID = "17m6hywZWlbGzBhKaNc58UCDMTwgfuiXt06nW8WVtkrg"
STOCK_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet=Stock"
VENTES_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet=Vente"

st.title("Gestion Dépôt - Bonheur")

# --- Lecture stock depuis Google Sheet ---
try:
    df = pd.read_csv(STOCK_URL)
    stock = {row[0]: float(row[1]) for _, row in df.iterrows()}
except:
    stock = {"beaufort":1, "33 export":2, "castel gm":0.5, "castel pm":0, "primus gm":0, "ngok":0, "jus gm":0, "heineken":0}

if "stock" not in st.session_state:
    st.session_state.stock = stock
if "vente_jour" not in st.session_state:
    st.session_state.vente_jour = 0
    st.session_state.benefice_jour = 0

prix = {"beaufort":9800, "33 export":9800, "castel gm":9600, "castel pm":7700, "primus gm":6000, "ngok":6000, "jus gm":5000, "heineken":9700}
cout = {"beaufort":8600, "33 export":8600, "castel gm":9200, "castel pm":6600, "primus gm":5800, "ngok":5200, "jus gm":4800, "heineken":9200}

st.write(f"Vente du jour : {st.session_state.vente_jour} FCFA")
st.write(f"Bénéfice du jour : {st.session_state.benefice_jour} FCFA")

if st.button("🌅 Nouveau jour - Remettre ventes à zéro"):
    st.session_state.vente_jour = 0
    st.session_state.benefice_jour = 0
    st.success("Nouveau jour commencé ! Stock gardé.")
    st.rerun()

choix = st.selectbox("Que veux-tu faire ?", ["Ajouter", "Vendre", "Voir stock"])
produit = st.selectbox("Produit", list(prix.keys()))
qte = st.number_input("Quantité", min_value=0.0, step=0.5)

if st.button("Valider"):
    if choix == "Ajouter":
        st.session_state.stock[produit] += qte
        st.success(f"Ajout Ok ! {produit} : {st.session_state.stock[produit]}")
    if choix == "Vendre":
        if st.session_state.stock[produit] >= qte:
            st.session_state.stock[produit] -= qte
            st.session_state.vente_jour += qte * prix[produit]
            st.session_state.benefice_jour += qte * (prix[produit] - cout[produit])
            st.success(f"Vente Ok ! Il reste {st.session_state.stock[produit]}")
        else:
            st.error("Pas assez de stock !")
    if choix == "Voir stock":
        st.write("Stock actuel :")
        st.write(st.session_state.stock)
        st.write(f"Vente du jour : {st.session_state.vente_jour} FCFA")
        st.write(f"Bénéfice du jour : {st.session_state.benefice_jour} FCFA")

st.info("Pour que le stock s'enregistre dans Google Sheet : après chaque journée, recopie ton stock final dans ta feuille Stock. Version 1 en ligne.")