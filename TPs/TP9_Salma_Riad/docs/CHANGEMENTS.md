# Modifications réalisées pour Salma Riad

Le dépôt ne contenait aucun commit au départ : le premier commit importe donc aussi
les fichiers existants. Les tests et le corpus ont été conservés sans modification.

| Fichiers réellement corrigés | Changement |
|---|---|
| `maintai/config.py` | Chargement de `.env` par chemin stable, priorité aux variables explicites. |
| `ui/app.py` | Clé technicien locale masquée par défaut et aide pour le rôle administrateur. |
| `maintai/llm.py` | Consigne explicite pour classifier « chauffe » en surchauffe. |
| `maintai/api/main.py`, `maintai/rag/answer.py` | Retrait d'annotations noqa devenues inutiles détectées par Ruff. |
| `pyproject.toml`, `requirements.txt`, `requirements-docker.txt` | Déclaration de python-dotenv, version installée figée dans les requirements. |
| `.dockerignore` | Exclusion des variantes de .env et de l'index local. |
| `README.md` | Démarrage local, rotation et reproduction des mesures. |
| `COMPTE_RENDU.md`, `docs/adr/008-reponses-et-citations.md` | Résultats expérimentaux réels, analyse et réponses au ticket de sortie. |
| `.github/workflows/ci.yml` à la racine du dépôt | Push tp9, pip check et Ruff sur scripts aussi. |

Fichiers ajoutés :

- `.gitignore` à la racine du dépôt ; le fichier existant du projet reste conservé.
- `scripts/start_local.py` : démarrage local sans doublon.
- `scripts/evaluate_tp9.py` : expériences réelles, attaques non filtrées en mémoire uniquement.
- `scripts/audit_security.py` : vérification de secrets et fichiers exclus.
- `scripts/render_report.py` : tableaux et documents construits à partir des mesures et jugements.
- `docs/PULL_REQUEST.md` : texte de PR prêt pour GitHub.
- `docs/mesures/` : réponses brutes, scores, durées, tests, dépendances, environnement et audit.
- `docs/captures/` : cinq captures réelles (données, question, citations, incident, prédiction).

État local non versionné : deux clés distinctes ont été renouvelées dans `.env` ;
l'index filtré a été reconstruit par l'administrateur (23 morceaux, une phrase retirée).
Les services fonctionnent sur les ports locaux 11434, 8000 et 8501. Les journaux,
modèles, données générées, index et environnement virtuel sont exclus de Git.

Adaptation de publication le 16/12/2026 : copie dans `TPs/TP9_Salma_Riad` du dépôt
`TahaBoutahar/project_X`, workflow dédié `.github/workflows/tp9-salma-riad.yml`,
chemin du test CI adapté à ce nouveau fichier, et script d'audit limité au TP9.
Les workflows et dossiers des autres étudiants restent inchangés.
Voir `PUBLICATION.md` pour les contrôles de publication, le lien et la CI.
