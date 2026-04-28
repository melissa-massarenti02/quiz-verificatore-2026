import streamlit as st
import time
import base64
import random
# IMPORTA IL DATABASE E LA MAPPA DELLE CATEGORIE
from domande import domande_db, mappa_categorie 

# --- CONFIGURAZIONE PAGINA ---
st.set_page_config(page_title="Ripasso Tecnico 2026", page_icon="🏎️", layout="centered")

# --- FUNZIONE LOGO ---
def get_base64_image(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except:
        return None

# --- CSS PERSONALIZZATO ---
st.markdown("""
<style>
    .stApp { background-color: #1a1a1a; color: white; }
    
    /* Bottoni principali */
    div.stButton > button {
        background-color: #e30613; color: white;
        border-radius: 8px; border: none;
        height: 3em; width: 100%; font-weight: bold;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #ff1a25; border: 1px solid white;
    }

    /* Box info e success */
    .stInfo { background-color: #2b2b2b; color: white; border-left: 5px solid #666666; }
    .stSuccess { background-color: #2b2b2b; color: #ffffff; border-left: 5px solid #e30613; }
    
    /* Splash screen */
    #splash-screen {
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;
        background-color: #1a1a1a; display: flex; justify-content: center;
        align-items: center; z-index: 9999;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] { background-color: #111111; border-right: 1px solid #333; }
    .stSelectbox label { color: white !important; }
</style>
""", unsafe_allow_html=True)

# --- LOGICA SCHERMATA INIZIALE (SPLASH SCREEN) ---
if 'init' not in st.session_state:
    st.session_state.init = False
    st.session_state.reveal = False

if not st.session_state.init:
    logo_base64 = get_base64_image("logo.png")
    if logo_base64:
        st.markdown(f'<div id="splash-screen"><img src="data:image/png;base64,{logo_base64}" width="300"></div>', unsafe_allow_html=True)
        time.sleep(2) 
    st.session_state.init = True
    st.rerun()

# --- SIDEBAR: LOGO E FILTRI ---
logo_base64 = get_base64_image("logo.png")
if logo_base64:
    st.sidebar.image("logo.png", width=150)
else:
    st.sidebar.title("MENU")
st.sidebar.markdown("---")

scelta_categoria = st.sidebar.selectbox(
    "SELEZIONA ARGOMENTO:", 
    list(mappa_categorie.keys())
)

# Pool completo della categoria scelta
pool_pieno = mappa_categorie[scelta_categoria]

# Selezione del numero di domande per il test
max_possibile = len(pool_pieno)
num_domande_test = st.sidebar.slider("QUANTE DOMANDE?", min_value=1, max_value=max_possibile, value=min(10, max_possibile))

if st.sidebar.button("GENERA NUOVO TEST"):
    # Crea una sottolista casuale senza ripetizioni
    st.session_state.test_pool = random.sample(pool_pieno, num_domande_test)
    st.session_state.test_idx = 0
    st.session_state.reveal = False
    st.session_state.current_pool_name = scelta_categoria
    st.rerun()

# --- LOGICA DI SESSIONE PER IL TEST ---
if 'test_pool' not in st.session_state or st.session_state.get('current_pool_name') != scelta_categoria:
    st.session_state.test_pool = random.sample(pool_pieno, min(num_domande_test, max_possibile))
    st.session_state.test_idx = 0
    st.session_state.reveal = False
    st.session_state.current_pool_name = scelta_categoria

# --- INTERFACCIA PRINCIPALE ---
st.title("Verifica Tecnica 2026")
st.caption(f"Modalità Test: {scelta_categoria}")

# Barra di progresso
progress_val = (st.session_state.test_idx + 1) / len(st.session_state.test_pool)
st.progress(progress_val)
st.write(f"Domanda **{st.session_state.test_idx + 1}** di **{len(st.session_state.test_pool)}**")

# Estrazione domanda attuale dal pool del test
q = st.session_state.test_pool[st.session_state.test_idx]

if isinstance(q, dict):
    st.info(f"**DOMANDA:**\n\n{q.get('domanda', 'Chiave mancante')}")
else:
    st.error("Errore nel formato della domanda nel database.")

col1, col2 = st.columns(2)

with col1:
    if st.button("VEDI RISPOSTA"):
        st.session_state.reveal = True

with col2:
    if st.button("PROSSIMA DOMANDA"):
        if st.session_state.test_idx < len(st.session_state.test_pool) - 1:
            st.session_state.test_idx += 1
            st.session_state.reveal = False
            st.rerun()
        else:
            st.balloons()
            st.success("🏁 Test completato! Clicca 'Genera Nuovo Test' per ricominciare.")

if st.session_state.reveal:
    st.success(f"**RISPOSTA:**\n\n{q['risposta']}")
    st.markdown(f"**Riferimento Normativo:** `{q['riferimento']}`")