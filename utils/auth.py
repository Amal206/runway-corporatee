# utils/auth.py
import os
import streamlit as st
import hmac

def check_password():
    """Vérifie le mot de passe admin"""
    
    def password_entered():
        """Vérifie si le mot de passe est correct"""
        if hmac.compare_digest(st.session_state["password"], st.secrets["admin_password"]):
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if st.session_state.get("password_correct", False):
        return True

    st.sidebar.markdown("## 🔐 Accès Admin")
    st.sidebar.text_input(
        "Mot de passe", 
        type="password", 
        on_change=password_entered, 
        key="password"
    )
    if "password_correct" in st.session_state:
        st.sidebar.error("😕 Mot de passe incorrect")
    return False

def get_admin_password():
    """Récupère le mot de passe depuis les secrets ou variables d'env"""
    if hasattr(st, "secrets") and "admin_password" in st.secrets:
        return st.secrets["admin_password"]
    return os.environ.get("RUNWAY_ADMIN_PASSWORD", "")