import json
import os
from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Configuration de la page
st.set_page_config(
    page_title="RUNWAY Corporate v1.1",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé pour un meilleur design
st.markdown("""
<style>
    /* Styles généraux */
    .main-header {
        background: linear-gradient(90deg, #1E3A8A 0%, #2563EB 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    
    .profile-card {
        background-color: #F9FAFB;
        border-radius: 10px;
        padding: 1.5rem;
        border-left: 4px solid #1E3A8A;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    
    .metric-card {
        background-color: white;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12);
        text-align: center;
    }
    
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 0.5rem;
    }
    
    .badge-primary {
        background-color: #1E3A8A;
        color: white;
    }
    
    .badge-success {
        background-color: #10B981;
        color: white;
    }
    
    .badge-warning {
        background-color: #F59E0B;
        color: white;
    }
    
    .step-container {
        background-color: #F3F4F6;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 1rem;
        border: 1px solid #E5E7EB;
    }
    
    .stButton > button {
        background-color: #1E3A8A;
        color: white;
        border-radius: 6px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: 600;
    }
    
    .stButton > button:hover {
        background-color: #2563EB;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.5s ease-in-out;
    }
</style>
""", unsafe_allow_html=True)

# Chemins
DATA_PATH = Path(__file__).parent / "data.json"

# Fonctions utilitaires
def load_data():
    """Charge les données depuis data.json"""
    try:
        with open(DATA_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("Fichier data.json non trouvé")
        return {}

def save_data(data):
    """Sauvegarde les données dans data.json"""
    with open(DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_profile_map(data):
    """Crée un mapping des profils par ID"""
    return {p["id"]: p for p in data.get("profils", [])}

def safe_filename(name):
    """Nettoie un nom pour en faire un nom de fichier sûr"""
    keep = "".join(ch for ch in name if ch.isalnum() or ch in ("-", "_", " "))
    return keep.strip().replace(" ", "_")

# Interface utilisateur
def render_header(data):
    """Affiche l'en-tête de l'application"""
    st.markdown(f"""
    <div class="main-header fade-in">
        <h1>{data['meta']['name']}</h1>
        <p style="font-size: 1.1rem;">{data['meta']['subtitle']}</p>
        <div style="display: flex; gap: 1rem; margin-top: 1rem;">
            <span class="badge badge-primary">{data['meta']['version']}</span>
            <span class="badge badge-success">{data['meta']['date']}</span>
            <span class="badge badge-warning">{data['meta']['protocol']}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_dashboard():
    """Affiche le dashboard admin"""
    st.markdown("## 📊 Dashboard d'activité")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #6B7280; font-size: 0.875rem;">PROFILS ACTIFS</h3>
            <p style="font-size: 2rem; font-weight: 600; color: #1E3A8A;">8</p>
            <p style="color: #10B981; font-size: 0.875rem;">↑ 2 nouveaux</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #6B7280; font-size: 0.875rem;">EXERCICES RÉALISÉS</h3>
            <p style="font-size: 2rem; font-weight: 600; color: #1E3A8A;">142</p>
            <p style="color: #F59E0B; font-size: 0.875rem;">↑ 12%</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #6B7280; font-size: 0.875rem;">TEMPS MOYEN</h3>
            <p style="font-size: 2rem; font-weight: 600; color: #1E3A8A;">3.5 min</p>
            <p style="color: #EF4444; font-size: 0.875rem;">↓ 0.5 min</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #6B7280; font-size: 0.875rem;">SATISFACTION</h3>
            <p style="font-size: 2rem; font-weight: 600; color: #1E3A8A;">94%</p>
            <p style="color: #10B981; font-size: 0.875rem;">↑ 5%</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Graphiques
    st.markdown("### 📈 Tendances d'utilisation")
    
    # Données d'exemple pour les graphiques
    df_usage = pd.DataFrame({
        'Date': pd.date_range(start='2026-01-01', periods=30, freq='D'),
        'Utilisations': [5, 8, 12, 15, 20, 18, 22, 25, 28, 30, 35, 32, 38, 40, 42, 
                        38, 35, 40, 45, 48, 52, 55, 58, 60, 65, 62, 68, 70, 75, 80]
    })
    
    fig = px.line(df_usage, x='Date', y='Utilisations', 
                  title='Évolution des utilisations',
                  labels={'Utilisations': 'Nombre d\'utilisations'})
    fig.update_layout(
        plot_bgcolor='white',
        hovermode='x unified',
        title_font_color="#1E3A8A"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Tableau des profils
    st.markdown("### 👥 Distribution des profils")
    
    df_profiles = pd.DataFrame({
        'Profil': ['P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8'],
        'Nom': ['Protecteur du Silo', 'Méfiant du Siège', 'Désengagé Silencieux', 
                'Défenseur de Statut', 'Résistant Réactif', 'Partenaire Engagé',
                'Surmené Matriciel', 'Stratège Politique'],
        'Fréquence': [120, 85, 45, 95, 60, 150, 40, 70],
        'Tendance': ['↑', '→', '↓', '↑', '→', '↑', '↑', '→']
    })
    
    st.dataframe(
        df_profiles,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Fréquence": st.column_config.ProgressColumn(
                "Fréquence",
                help="Nombre d'activations",
                min_value=0,
                max_value=200,
                format="%d"
            )
        }
    )

def render_profile_card(profile):
    """Affiche une carte de profil stylisée"""
    badge_type = "badge-primary" if profile['type'] == 'principal' else "badge-success"
    
    st.markdown(f"""
    <div class="profile-card fade-in">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <h3 style="margin: 0;">{profile['id']} — {profile['name']}</h3>
            <span class="badge {badge_type}">{profile['type']}</span>
        </div>
        <p style="color: #4B5563; margin-top: 0.5rem;"><strong>Fondements :</strong> {profile['fondements']}</p>
        <details>
            <summary style="color: #1E3A8A; cursor: pointer;">Voir plus</summary>
            <p><strong>Observables :</strong> {profile['obs']}</p>
            <p><strong>Non observables :</strong> {profile['non_obs']}</p>
            <p><strong>Déclencheurs :</strong> {profile['declencheurs']}</p>
            <p><strong>Priorité :</strong> {profile['priority']}</p>
            <p><strong>Script :</strong> {profile['script']}</p>
            <p><strong>Régulation :</strong> {profile['self_reg']}</p>
        </details>
    </div>
    """, unsafe_allow_html=True)

def render_rela2_step(step):
    """Affiche une étape RELA² stylisée"""
    colors = {
        'R': '#EF4444',
        'E': '#F59E0B',
        'L': '#10B981',
        'A²': '#1E3A8A'
    }
    
    color = colors.get(step['step'], '#6B7280')
    
    st.markdown(f"""
    <div class="step-container" style="border-left-color: {color};">
        <div style="display: flex; align-items: center; gap: 1rem;">
            <div style="background-color: {color}; color: white; width: 40px; height: 40px; 
                        border-radius: 50%; display: flex; align-items: center; 
                        justify-content: center; font-weight: bold;">
                {step['step']}
            </div>
            <div>
                <h4 style="margin: 0;">{step['title']}</h4>
                <p style="color: #6B7280; margin: 0;">{step['goal']}</p>
            </div>
        </div>
        <div style="margin-top: 1rem;">
            <p><strong>Phrases-types :</strong></p>
            <ul style="color: #4B5563;">
    """, unsafe_allow_html=True)
    
    for phrase in step['phrases']:
        st.markdown(f"<li>{phrase}</li>", unsafe_allow_html=True)
    
    st.markdown("</ul></div></div>", unsafe_allow_html=True)

def render_scoring_tool(data):
    """Affiche l'outil de scoring amélioré"""
    st.markdown("## 🎯 Scoring dynamique")
    st.caption("Repérage opérationnel - Non diagnostique")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Indices observables")
        model = data.get("scoring_model", {})
        scores = {pid: 0 for pid in get_profile_map(data).keys()}
        
        for signal in model.get("signals", []):
            if st.checkbox(signal["label"], key=f"sig_{signal['key']}"):
                for pid, weight in signal["weights"].items():
                    if pid in scores:
                        scores[pid] += weight
    
    with col2:
        st.markdown("### Protection perçue")
        protected = st.radio(
            "Ce qui semble protégé",
            ["", "Autonomie / territoire", "Sécurité / peur de l'erreur", 
             "Statut / image / influence", "Énergie / surcharge", "Coopération (solution)"],
            index=0
        )
        
        # Mise à jour des scores selon la protection
        protection_weights = {
            "Autonomie / territoire": {"P1": 2, "P5": 1},
            "Sécurité / peur de l'erreur": {"P2": 2, "P3": 1, "P7": 1},
            "Statut / image / influence": {"P4": 2, "P8": 2},
            "Énergie / surcharge": {"P7": 3},
            "Coopération (solution)": {"P6": 3}
        }
        
        if protected in protection_weights:
            for pid, weight in protection_weights[protected].items():
                if pid in scores:
                    scores[pid] += weight
    
    # Affichage des résultats
    if any(scores.values()):
        st.markdown("### 📊 Résultats")
        
        # Création du graphique radar
        pmap = get_profile_map(data)
        top_profiles = sorted(
            [(pid, score) for pid, score in scores.items() if score > 0],
            key=lambda x: x[1], reverse=True
        )[:3]
        
        for pid, score in top_profiles:
            profile = pmap[pid]
            with st.container():
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown(f"""
                    <div style="background-color: #F3F4F6; padding: 1rem; border-radius: 8px; margin-bottom: 0.5rem;">
                        <strong>{profile['name']}</strong><br>
                        <span style="color: #6B7280;">{profile['priority']}</span>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f"<h3 style='color: #1E3A8A;'>{score}</h3>", unsafe_allow_html=True)
                
                with st.expander("Voir le script"):
                    st.info(profile['script'])
                    st.success(profile['self_reg'])

def main():
    """Fonction principale"""
    # Chargement des données
    data = load_data()
    if not data:
        st.error("Impossible de charger les données")
        return
    
    # Affichage de l'en-tête
    render_header(data)
    
    # Barre latérale de navigation
    with st.sidebar:
        st.image("https://via.placeholder.com/300x100/1E3A8A/ffffff?text=RUNWAY+Corporate", use_container_width=True)
        st.markdown("---")
        
        menu = st.radio(
            "Navigation",
            ["🏠 Accueil", "📚 Lexique", "🔄 RELA²", "🤝 Assistant RELA²", 
             "🎯 Scoring", "👥 Profils", "📊 Dashboard", "📄 Export PDF", 
             "⚙️ Admin"]
        )
        
        st.markdown("---")
        st.caption("© 2026 RUNWAY Corporate")
    
    # Routage
    if menu == "🏠 Accueil":
        st.markdown("## 🎯 Parcours recommandé")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            <div class="metric-card">
                <h4>1. Couche 0</h4>
                <p>Régulation personnelle</p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class="metric-card">
                <h4>2. Profil</h4>
                <p>Identification</p>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div class="metric-card">
                <h4>3. Assistant</h4>
                <p>Application RELA²</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("### Objectifs")
        for obj in data.get("objectifs", []):
            st.markdown(f"- {obj}")
    
    elif menu == "📚 Lexique":
        st.markdown("## 📚 Lexique fondamental")
        for item in data.get("lexique", []):
            with st.expander(f"**{item['concept']}**"):
                st.write(item['definition'])
    
    elif menu == "🔄 RELA²":
        st.markdown("## 🔄 Protocole RELA²")
        for step in data.get("rela2", []):
            render_rela2_step(step)
    
    elif menu == "🤝 Assistant RELA²":
        st.markdown("## 🤝 Assistant RELA²")
        pmap = get_profile_map(data)
        profile_id = st.selectbox(
            "Profil activé",
            options=list(pmap.keys()),
            format_func=lambda x: f"{x} — {pmap[x]['name']}"
        )
        
        if profile_id:
            profile = pmap[profile_id]
            context = st.text_area("Contexte (optionnel)")
            
            st.markdown("### 📝 Script personnalisé")
            st.info(profile['script'])
            st.success(profile['self_reg'])
    
    elif menu == "🎯 Scoring":
        render_scoring_tool(data)
    
    elif menu == "👥 Profils":
        st.markdown("## 👥 Les 8 profils")
        
        # Filtres
        col1, col2 = st.columns(2)
        with col1:
            filter_type = st.selectbox("Filtrer par type", ["Tous", "principal", "complémentaire"])
        with col2:
            search = st.text_input("Rechercher", placeholder="Nom ou ID...")
        
        # Affichage des profils
        for profile in data.get("profils", []):
            if filter_type != "Tous" and profile['type'] != filter_type:
                continue
            if search and search.lower() not in profile['name'].lower() and search not in profile['id']:
                continue
            render_profile_card(profile)
    
    elif menu == "📊 Dashboard":
        render_dashboard()
    
    elif menu == "📄 Export PDF":
        st.markdown("## 📄 Export PDF")
        
        pmap = get_profile_map(data)
        selected = st.multiselect(
            "Profils à inclure",
            options=list(pmap.keys()),
            default=list(pmap.keys()),
            format_func=lambda x: f"{x} — {pmap[x]['name']}"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            include_rela2 = st.checkbox("Inclure RELA²", value=True)
        with col2:
            include_memento = st.checkbox("Inclure mémento", value=True)
        
        if st.button("📥 Générer PDF", type="primary"):
            # Simulation de génération PDF
            with st.spinner("Génération du PDF en cours..."):
                import time
                time.sleep(2)
                st.success("PDF généré avec succès!")
                st.download_button(
                    "📥 Télécharger",
                    data="Simulation PDF",
                    file_name=f"{safe_filename(data['meta']['name'])}_Export.pdf",
                    mime="application/pdf"
                )
    
    elif menu == "⚙️ Admin":
        st.markdown("## ⚙️ Mode Admin")
        
        # Vérification du mot de passe
        password = st.text_input("Mot de passe admin", type="password")
        
        if password == st.secrets.get("admin_password", os.environ.get("RUNWAY_ADMIN_PASSWORD", "admin123")):
            st.success("Accès autorisé")
            
            tabs = st.tabs(["Profils", "Lexique", "RELA²", "Configuration"])
            
            with tabs[0]:
                st.markdown("### Édition des profils")
                profils = data.get("profils", [])
                profil_index = st.selectbox(
                    "Sélectionner un profil",
                    range(len(profils)),
                    format_func=lambda i: f"{profils[i]['id']} — {profils[i]['name']}"
                )
                
                if profil_index is not None:
                    p = profils[profil_index]
                    
                    with st.form(f"edit_profile_{p['id']}"):
                        p['name'] = st.text_input("Nom", p['name'])
                        p['type'] = st.selectbox("Type", ["principal", "complémentaire"], 
                                                 index=0 if p['type'] == "principal" else 1)
                        p['fondements'] = st.text_area("Fondements", p['fondements'])
                        p['obs'] = st.text_area("Observables", p['obs'])
                        p['non_obs'] = st.text_area("Non observables", p['non_obs'])
                        p['declencheurs'] = st.text_area("Déclencheurs", p['declencheurs'])
                        p['priority'] = st.text_input("Priorité RELA²", p['priority'])
                        p['script'] = st.text_area("Script d'ancrage", p['script'])
                        p['self_reg'] = st.text_area("Régulation Couche 0", p['self_reg'])
                        
                        if st.form_submit_button("💾 Enregistrer"):
                            profils[profil_index] = p
                            data['profils'] = profils
                            save_data(data)
                            st.success("Profil mis à jour!")
            
            with tabs[1]:
                st.markdown("### Édition du lexique")
                lexique = data.get("lexique", [])
                
                for i, item in enumerate(lexique):
                    with st.expander(f"{item['concept']}"):
                        item['concept'] = st.text_input("Concept", item['concept'], key=f"lex_c_{i}")
                        item['definition'] = st.text_area("Définition", item['definition'], key=f"lex_d_{i}")
                
                if st.button("💾 Enregistrer lexique"):
                    data['lexique'] = lexique
                    save_data(data)
                    st.success("Lexique mis à jour!")
            
            with tabs[2]:
                st.markdown("### Édition RELA²")
                steps = data.get("rela2", [])
                
                for i, step in enumerate(steps):
                    with st.expander(f"{step['step']} — {step['title']}"):
                        step['title'] = st.text_input("Titre", step['title'], key=f"re_t_{i}")
                        step['goal'] = st.text_input("But", step['goal'], key=f"re_g_{i}")
                        phrases = st.text_area(
                            "Phrases (1 par ligne)", 
                            "\n".join(step['phrases']), 
                            key=f"re_p_{i}"
                        )
                        step['phrases'] = [p.strip() for p in phrases.split("\n") if p.strip()]
                
                if st.button("💾 Enregistrer RELA²"):
                    data['rela2'] = steps
                    save_data(data)
                    st.success("RELA² mis à jour!")
            
            with tabs[3]:
                st.markdown("### Configuration")
                st.json({
                    "version": data['meta']['version'],
                    "date": data['meta']['date'],
                    "profils": len(data.get("profils", [])),
                    "lexique": len(data.get("lexique", []))
                })
                
                if st.button("📥 Exporter data.json"):
                    st.download_button(
                        "Télécharger",
                        data=json.dumps(data, ensure_ascii=False, indent=2),
                        file_name="data.json",
                        mime="application/json"
                    )
        else:
            if password:
                st.error("Mot de passe incorrect")

if __name__ == "__main__":
    main()