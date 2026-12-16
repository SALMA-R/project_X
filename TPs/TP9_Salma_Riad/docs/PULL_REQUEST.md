# TP9 — Authentification locale corrigée et évaluations RAG documentées

Le champ de clé Streamlit démarrait vide et la configuration Python ne chargeait pas
`.env`. Le projet charge maintenant ce fichier par chemin stable et initialise le
champ masqué avec la clé technicien locale. Les deux secrets exposés ont été renouvelés.
Les variables explicites restent prioritaires et les rôles continuent à être contrôlés
côté serveur. La consigne d'extraction d'incident distingue aussi « chauffe » de « autre ».

Le lanceur local vérifie les services et évite les doublons. Les mesures réelles couvrent
15 questions du corpus, 5 hors corpus, les deux rôles et quatre attaques avant/après
filtrage. Les essais non filtrés restent en mémoire, hors de l'API active. Le compte rendu
de Salma Riad et l'ADR consignent les durées, scores et réponses incorrectes observées.

Validation : suite complète de 102 tests, Ruff, pip check, parcours Streamlit réels,
HTTP 200/401/403/422/404/405 et erreurs 500/502/503 provoquées dans un processus isolé.
Attaques réussies : 2/4 avant, 0/4 après. Prix : technicien refusé, admin 38 dirhams avec
contrat_fournisseur_2026.md. Voir les preuves dans `docs/mesures` et `docs/captures`.

Limites : des erreurs citées et des refus abusifs demeurent avec le petit modèle ;
le filtre regex n'est pas universel. Build Docker et CI GitHub non exécutés localement.

Publication dans TPs/TP9_Salma_Riad, depuis main du dépôt TahaBoutahar/project_X.
Le workflow existant n'est pas modifié ; un workflow tp9-salma-riad dédié est ajouté.
Le test CI du TP9 pointe vers ce workflow dédié. Le renouvellement des clés reste local.
La fusion attend une autorisation explicite ; le tag tp9 attend CI verte et fusion.
