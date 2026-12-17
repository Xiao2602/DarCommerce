# Guide d'installation

Temps estime : 10 minutes. Teste sous Windows 10/11, macOS et Linux.

## 1. Prerequis

| Outil | Version recommandee | Commande pour verifier |
|---|---|---|
| Python | 3.11 ou plus recent | `python --version` |
| pip | Inclus avec Python | `python -m pip --version` |
| FastAPI CLI | Installe via `requirements.txt` | `fastapi --version` |
| Git | Optionnel : utile pour recuperer le depot | `git --version` |

Le projet n'a besoin ni de serveur de base de donnees ni de Docker.

## 2. Recuperer le code

Si le projet est fourni sous forme d'archive, dezippez-la, puis ouvrez un
terminal dans le dossier `darcommerce-api`.

```powershell
cd C:\chemin\vers\darcommerce-api
```

Verifiez que les fichiers suivants sont presents :

```text
app\
data\
tests\
requirements.txt
```

## 3. Creer et activer un environnement virtuel

### Windows - PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

Si PowerShell bloque l'execution du script d'activation :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Alternative Windows - invite de commandes (`cmd.exe`) :

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

### macOS - Terminal

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

### Linux - Terminal

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

Une fois active, le prompt commence normalement par `(.venv)`.

## 4. Installer les dependances

Avec l'environnement virtuel actif :

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Les paquets principaux sont FastAPI, Uvicorn et Pandas. Pytest est inclus pour
les tests.

## 5. Lancer l'application

Toujours depuis le dossier `darcommerce-api` :

```powershell
fastapi dev app/main.py
```

Resultat attendu : la commande affiche l'adresse locale
`http://127.0.0.1:8000` et reste active. Dans un autre terminal, ouvrez :

- [Swagger UI](http://127.0.0.1:8000/docs)
- [Redoc](http://127.0.0.1:8000/redoc)
- [Etat de sante](http://127.0.0.1:8000/sante)

Pour lancer uniquement l'application, un autre moyen disponible est :

```powershell
python -m uvicorn app.main:app --reload
```

Pour arrêter le serveur : `Ctrl+C`.

## 6. Verifier que tout fonctionne

Laissez le serveur actif, puis ouvrez un second terminal, placez-vous dans
`darcommerce-api` et activez l'environnement virtuel.

Lancez :

```powershell
pytest
```

Resultat attendu :

```text
7 passed
```

Sur Swagger UI (`/docs`) :

1. Ouvrez `GET /sante`.
2. Cliquez sur **Try it out**, puis sur **Execute**.
3. La reponse doit avoir le statut `200` et
   `"nb_commandes": 14455`.

Test facultatif depuis le terminal :

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/stats/delais?region=Marrakech-Safi"
```

## Configuration

Le projet utilise par defaut le fichier CSV suivant :

```text
data/darcommerce_commandes_2025.csv
```

Pour charger un autre CSV, definissez `DARCOMMERCE_DATA` avant de lancer
l'application.

| Variable | Role | Valeur par defaut |
|---|---|---|
| `DARCOMMERCE_DATA` | Chemin vers le fichier CSV des commandes | `data/darcommerce_commandes_2025.csv` |

### Windows - PowerShell

```powershell
$env:DARCOMMERCE_DATA="C:\chemin\vers\commandes.csv"
fastapi dev app/main.py
```

### macOS/Linux

```bash
export DARCOMMERCE_DATA="/chemin/vers/commandes.csv"
fastapi dev app/main.py
```

## Problemes frequents

| Symptome | Cause probable | Solution |
|---|---|---|
| `py : The term 'py' is not recognized` | Lanceur Python Windows absent | Installez Python depuis python.org, cochez **Add Python to PATH**, puis ouvrez une nouvelle session. Utilisez `python -m venv .venv` comme alternative. |
| `cannot be loaded because running scripts is disabled` | Politique PowerShell restrictive | Lancez `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, puis reactivez `.venv\Scripts\Activate.ps1`. |
| `No module named pandas` | Dependances installees hors du `.venv` ou environnement non active | Activez `.venv`, puis lancez `python -m pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named app` | Commande lancee hors du dossier `darcommerce-api` | Placez-vous dans le dossier contenant `app/` et `requirements.txt`, puis relancez la commande. |
| `No such file or directory: ...darcommerce_commandes_2025.csv` | Archive incomplete ou dossier lance depuis un mauvais emplacement | Verifiez la presence de `data/darcommerce_commandes_2025.csv` et lancez depuis `darcommerce-api`. |
| `Address already in use` ou port 8000 utilise | Une autre application occupe le port 8000 | Lancez `fastapi dev app/main.py --port 8001`, puis ouvrez `http://127.0.0.1:8001/docs`. |
| `pytest` affiche moins de 7 tests reussis | Code, donnees ou dependances incomplets | Faites `python -m pip install -r requirements.txt`, verifiez que le CSV est present, puis relancez `python -m pytest`. |
| `DARCOMMERCE_DATA` semble ignore | Le serveur a ete lance avant la variable ou avec un autre terminal | Fermez le serveur, definissez la variable dans le meme terminal, puis relancez l'application. |

## Mise a jour

Depuis le dossier du projet et avec `.venv` actif :

```powershell
python -m pip install --upgrade -r requirements.txt
```

## Desinstallation

Arretez l'application, puis, depuis le dossier `darcommerce-api`, supprimez
uniquement l'environnement virtuel :

### Windows

```powershell
deactivate
Remove-Item -Recurse -Force .venv
```

### macOS/Linux

```bash
deactivate
rm -rf .venv
```
