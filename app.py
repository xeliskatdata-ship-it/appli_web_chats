import streamlit as st
import pandas as pd
import os
from streamlit_option_menu import option_menu
from streamlit_authenticator import Authenticate

# ── Configuration de la page ──────────────────────────────────────────────────
st.set_page_config(
    layout="wide",
    page_title="Bienvenue sur ma page",
    page_icon="🐱",
    )

# ── CSS personnalisé ──────────────────────────────────────────────────────────

st.markdown("""
<style>
    /* Fond de l'application */
    .stApp {
        background-color: #fdf6f0;
    }

    /* Style de la barre latérale */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 2px solid #fff3e0;
    }

    /* Personnalisation du texte de bienvenue */
    .bienvenue {
        font-size: 18px;
        font-weight: bold;
        color: #5d4037;
        padding: 10px 0px;
        text-align: center;
        border-bottom: 1px solid #eee;
        margin-bottom: 20px;
    }

    /* Titres principaux */
    h1 {
        color: #000000 !important;
        font-family: 'Trebuchet MS', sans-serif;
        text-align: center; 
    }

    /* Customisation des boutons Streamlit */
    .stButton>button {
        background-color: #e65100;
        color: white;
        border-radius: 10px;
        border: none;
        transition: 0.3s;
    }

    .stButton>button:hover {
        background-color: #bf360c;
        color: white;
        transform: scale(1.02);
    }
    
    /* Bouton déconnexion dans la sidebar */
    [data-testid="stSidebar"] .stButton>button {
        background-color: #000000;
        color: white;
}

    [data-testid="stSidebar"] .stButton>button:hover {
        background-color: #333333;
        color: white;
}
            
    /* Style du footer */
    .footer-custom {
        text-align: center;
        color: #bcaaa4;
        font-size: 14px;
        padding: 20px;
    }

    /* Rendre les labels du formulaire de login visibles */
    label {
        color: #333333 !important;
}

    /* Forcer le texte dans les inputs */
    input {
    color: #ffffff !important;
}


</style>
""", unsafe_allow_html=True)


# ── Chargement des utilisateurs depuis CSV ────────────────────────────────────

@st.cache_data
def load_users():
    df = pd.read_csv("users.csv")
    credentials = {"usernames": {}}
    for _, row in df.iterrows():
        credentials["usernames"][row["name"]] = {
            "name":                 row["name"],
            "password":             row["password"],
            "email":                row["email"],
            "failed_login_attemps": int(row["failed_login_attemps"]),
            "logged_in":            bool(row["logged_in"]),
            "role":                 row["role"]
        }
    return credentials

credentials = load_users()

# ── Création de l'authenticator ───────────────────────────────────────────────

authenticator = Authenticate(
    credentials,
    "chat_gallery_cookie",
    "chat_gallery_secret_key_42",
    30
)
# ── Formulaire de connexion ───────────────────────────────────────────────────

authenticator.login(location='main')

# ── Gestion des états d'authentification ──────────────────────────────────────
if st.session_state["authentication_status"] is False:
    st.error("❌ Nom d'utilisateur ou mot de passe incorrect.")

elif st.session_state["authentication_status"] is None:
    st.warning("Veuillez entrer votre nom d'utilisateur et votre mot de passe.")
    st.info("Compte disponible à utiliser pour ce site : admin / admin123")

elif st.session_state["authentication_status"]:

# ── SIDEBAR ───────────────────────────────────────────────────────────────

    with st.sidebar:
        # Message de bienvenue
        username = st.session_state["name"]
        
        # Bouton de déconnexion
        authenticator.logout("🚪 Déconnexion")

        # Menu de navigation
        selection = option_menu(
            menu_title="Bienvenue root",
            options=["🐱 Accueil", "🐱 Les photos de mes chats"],
            icons=["house-heart", "camera"],
            menu_icon="list",
            default_index=0,
            styles={
                "container":       {"background-color": "#090808"},
                "icon":            {"color": "#b400e6"},
                "nav-link":        {"font-size": "20px", "color": "#c5b9c9"},
                "nav-link-selected": {"background-color": "#bb03e9", "color": "white"},
            }
        )

        st.markdown("---")

# ── PAGE ACCUEIL OPTIMISÉE ──────────────────────────────────────────────────

    if selection == "🐱 Accueil":
        st.title("Bienvenue sur ma page !")
        st.markdown("---")
        st.image("image/chat_laura.jpg")

                
        
    # ── PAGE ALBUM PHOTOS ─────────────────────────────────────────────────────
    elif selection == "🐱 Les photos de mes chats":
        st.title("Album Photos — Nos Chats")
        st.markdown("A découvrir")
        st.markdown("---")

        # Liste des photos de chats
        cats = [
            {"file": "image/chat_laura.jpg", "caption": "Laura — le joueur"},
            {"file": "image/chat_zoe.jpg", "caption": "Zoe — la douce"},
            {"file": "image/chat_mimi.jpg", "caption": "Mimi — la timide"},
        ]

        # Affichage 3 images par ligne
        for i in range(0, len(cats), 3):
            col1, col2, col3 = st.columns(3)
            cols = [col1, col2, col3]

            for j, col in enumerate(cols):
                if i + j < len(cats):
                    cat = cats[i + j]
                    with col:
                        if os.path.exists(cat["file"]):
                            st.image(
                                cat["file"],
                                caption=cat["caption"],
                                use_container_width=True
                            )
                        else:
                            st.warning(f"Image introuvable : {cat['file']}")

            st.markdown("")  # espace entre les lignes

        st.markdown("---")
        st.markdown(
            "<p style='text-align:center; color:#bcaaa4;'>Mes chats © 2025</p>",
            unsafe_allow_html=True
        )
