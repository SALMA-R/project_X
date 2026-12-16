# Publication GitHub — Salma Riad

Date : 16/12/2026.

- Dépôt partagé : https://github.com/TahaBoutahar/project_X
- Branche : `tp9-salma-riad`, créée depuis `origin/main` (`decf48a`).
- Dossier : `TPs/TP9_Salma_Riad`.
- Lien de branche : https://github.com/TahaBoutahar/project_X/tree/tp9-salma-riad/TPs/TP9_Salma_Riad
- Le workflow existant `.github/workflows/ci.yml` est conservé sans modification.
- Workflow ajouté : `.github/workflows/tp9-salma-riad.yml`, limité au TP9 de Salma.
- Le test de configuration CI lit ce nouveau workflow ; aucune assertion n'est supprimée.
- Les deux clés locales ont été renouvelées ; aucune clé ni fichier .env n'est copié.
- `.env`, `.venv`, `.git`, index, caches, logs, mlruns et temporaires sont exclus.
- Cinq captures réelles, code, corpus, tests, compte rendu et ADR 008 sont inclus.

Les nouvelles preuves sont dans `docs/mesures/pytest-publication.txt` et
`docs/mesures/audit-securite-publication.json`. Les fichiers de mesures du 15 décembre
sont conservés comme preuves historiques ; aucune expérience n'est inventée.

Le tag `tp9` est absent du dépôt distant lors du contrôle préalable. Aucun tag créé.
La fusion attend une autorisation explicite après validation de la CI. Le lien vers
`main` sera confirmé uniquement après la fusion effective. Aucun force push.

## Vérifications locales

- 102 passed, 4 warnings in 43.93s.
- Ruff : All checks passed.
- pip check : No broken requirements found.
- Le dossier et le workflow sont les seuls chemins ajoutés.

Contrôle actualisé le 16 décembre 2026 : deux clés locales renouvelées, aucune API locale en écoute sur 8000/8501 lors du contrôle. Les cinq captures ont été inspectées : champs de clés masqués. Le workflow dédié limite les droits par défaut à la lecture et annule les exécutions dépassées de sa propre branche. Le test CI vérifie aussi le contexte Docker hérité du dossier de travail.
