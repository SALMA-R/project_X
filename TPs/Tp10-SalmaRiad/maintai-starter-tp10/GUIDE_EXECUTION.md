# Guide d'exécution du TP10 (Windows, pour débutant)

## A. Installer (une seule fois)
1. Installez **Python 3.11** depuis python.org. Cochez « Add python.exe to PATH ».
2. Extrayez le zip.
3. Ouvrez le dossier `maintai-starter-tp10` dans VS Code, puis Terminal > Nouveau terminal (PowerShell).
4. Lancez, ligne par ligne :

```powershell
py -3.11 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

`(.venv)` doit apparaître au début de la ligne. L'installation prend quelques minutes.

## B. Exécuter le TP (dans cet ordre)

```powershell
python -m maintai.dataset
python -m maintai.train
python -m pytest
python -m maintai.evaluation --cout-panne 10000 --cout-alerte 1500
python -m maintai.explain
```

Résultats attendus : `133 passed` ; seuil le moins cher `0.15` ; la vibration est la variable la plus importante.

## C. Voir l'API dans le navigateur
1. `copy .env.example .env`
2. Ouvrez `.env` et remplacez `changez-moi` par une clé, par exemple `ma-cle-123`.
3. `uvicorn maintai.api.main:app --reload --env-file .env`
4. Ouvrez http://localhost:8000/docs
5. Ouvrez `POST /v1/explain`, cliquez **Try it out**, mettez votre clé dans `X-API-Key` (ou via **Authorize**), puis **Execute**.
6. Pour arrêter : `Ctrl + C`.

## D. Interface graphique (facultatif)
Gardez l'API lancée. Dans un 2e terminal :

```powershell
.venv\Scripts\Activate.ps1
python -m streamlit run ui/app.py
```

Ouvrez http://localhost:8501 et saisissez la même clé.

## E. Rendre le TP sur GitHub
1. Copiez le contenu du dossier dans `TP/TP10` du dépôt de votre groupe.
2. Placez le dossier `.github` **à la racine du dépôt** (pas dans TP/TP10).
3. Complétez les « … » de `COMPTE_RENDU.md` (groupe, membres), la fiche et l'ADR.
4. À la racine du dépôt :

```powershell
git checkout -b tp10
git add .github TP/TP10
git commit -m "TP10 : evaluation, explication, documentation"
git push -u origin tp10
```

5. Sur GitHub, créez la pull request et attendez que la CI soit verte.
6. Fusionnez dans `main`, puis :

```powershell
git checkout main
git pull
git tag v1.0.0
git push origin v1.0.0
```

7. Complétez les parties 4 et 7 du compte rendu (liens, état de la CI, tag).

Les parties avec Ollama (TP8 et TP9) ne sont pas nécessaires pour le TP10.
