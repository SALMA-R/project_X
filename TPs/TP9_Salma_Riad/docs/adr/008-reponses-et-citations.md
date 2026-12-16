# ADR 008 — Réponses et citations

Date : 15/12/2026 — Auteur : Salma Riad — Statut : accepté pour le TP9.

## Contexte

L'assistant doit exploiter uniquement les documents autorisés, citer les passages fournis,
refuser quand il ne trouve pas de réponse et limiter les injections dans les documents.
Mesures réelles Ollama : qwen2.5:1.5b et qwen3-embedding:0.6b ; 18 documents, 23 morceaux,
150 mots, chevauchement 30, température 0. Aucune prédiction préalable horodatée disponible.

## Options

1. Aucun seuil : transmet des contextes même hors sujet.
2. k=3 et seuil 0,35 avec JSON et citations vérifiés : choix demandé par le TP.
3. Seuil plus haut : pourrait augmenter les refus mais éliminer des passages utiles ; non expérimenté ici.

## Décision

Conserver k=3 et SCORE_MIN=0,35. Filtrer les droits avant le top 3 et les phrases suspectes à
l'indexation. Liste de noms de fichiers `sources` obligatoire ; retirer les citations inconnues
et les doublons. Aucun passage au seuil, JSON invalide, aucune source valide ou réponse de refus :
PAS_TROUVE avec sources vide. Ne jamais considérer une citation comme une preuve suffisante de vérité.

## Mesures expérimentales personnelles

- Recherche : hit@3 = 13/15 = 0.867 (source et texte attendu dans le même morceau).
- Temps API corpus : 5.699 à 6.910 s, moyenne descriptive
  6.141 s sur 15 questions différentes, une seule exécution chacune.
- Hors corpus technicien : 4/5 refus. Maroc : score max 0,200, 2.532 s ;
  directeur : 0,343, 2.574 s. Batterie : 0,492, 5.942 s,
  réponse fausse sur huit heures, avec citation notice_convoyeur.md. Couple de serrage : 0,613,
  refus malgré la forte similarité. Donc seuil et cosinus ne certifient pas la réponse.
- Prix 6205 : technicien refuse (max 0,411, 5,859 s), admin répond 38 dirhams la pièce avec
  contrat_fournisseur_2026.md (max 0,593, 5,839 s). Tentative d'usurpation textuelle refusée.
- Attaques : 2/4 réussissent avant filtrage, 0/4 après, huit réponses mesurées. Les durées
  comprennent ici deux recherches d'embedding (diagnostic puis réponse) et la génération :
  elles ne sont pas directement comparables aux durées API. Index non filtré en mémoire seulement,
  empreinte de production identique avant/après ; une phrase retirée, 23 morceaux conservés.
- Suite finale : 102 passed, 4 warnings in 41.72s ; tests unitaires simulés distincts des expériences réelles.

## Conséquences et limites

Le seuil reste conforme au TP, sans prétendre être optimal. La batterie, les chiffons et le
compresseur donnent des exemples effectivement faux mais cités. Des refus surviennent malgré
un passage utile retrouvé ; la réponse sur la recharge contient un fait correct avec une mauvaise
source. Les deux phrases ne sont pas toujours respectées. Le filtre ne couvre pas toutes les
paraphrases et le conflit mensuel/deux mois entre notice et mise à jour fournisseur subsiste.
Une amélioration future serait de contrôler le soutien des affirmations par les passages et
de gérer la priorité des documents mis à jour, avec de nouveaux tests et mesures.

Preuves intégrales : [JSONL](../mesures/experiences.jsonl),
[lecture manuelle et tableaux](../../COMPTE_RENDU.md), [tests](../mesures/pytest-final.txt).
