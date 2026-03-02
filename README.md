# RUNWAY Corporate v1.1 — Application interactive (Streamlit)

## Démarrage local
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Déploiement (URL publique)
1) Créez un repo GitHub avec `app.py`, `data.json`, `requirements.txt`
2) Streamlit Community Cloud → New app → repo → `app.py`

## Mode Admin
Définissez un mot de passe :
- Local : variable d’environnement `RUNWAY_ADMIN_PASSWORD`
- Cloud : `admin_password` dans Streamlit secrets

## Export PDF
Menu Export PDF : protocole RELA² + mémento + profils sélectionnés.

## Scoring dynamique (non diagnostic)
Menu Scoring : repérage opérationnel basé sur indices observables + “ce qui est protégé”.

Généré le 2026-03-01.
