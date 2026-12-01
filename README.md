# PawMatch

Plateforme d'adoption d'animaux basée sur une **architecture SOA** : un consumer Angular appelle un bus de services (ESB Mule) qui orchestre des services REST, un service SOAP et une API publique.

## Architecture

```
Consumer (Angular)
       │
   ESB Mule  :4000
       ├── Service Animaux      (FastAPI)       :8000
       ├── Service Adoptants    (FastAPI)       :8001
       ├── Service Compatibilité (SOAP, Java)   :8090
       └── API publique API Ninjas (infos sur les espèces)
```

## Structure

```
PawMatch/
├── consumer/             Application Angular
├── ESB/                  Bus de services Mule (flux dans src/main/mule/pawmatch.xml)
├── serviceAnimaux/       Service REST FastAPI : liste, ajout, adoption d'un animal
├── ServiceAdoptants/     Service REST FastAPI : adoptants et connexion
└── CompatibiliteWS/      Service SOAP Java : vérification de compatibilité adoptant/animal
```

## Fonctionnalités exposées par l'ESB

| Route | Rôle |
|---|---|
| `GET /animaux`, `POST /animaux` | Consulter et ajouter des animaux |
| `POST /adoption/{idAnimal}/{idAdoptant}` | Adopter un animal (avec vérification de compatibilité) |
| `GET /adoptants`, `GET /adoptants/{id}` | Consulter les adoptants |
| `POST /login` | Connexion d'un adoptant |
| `GET /especes/{nom}` | Informations sur une espèce (API Ninjas) |

## Lancer le projet

Prérequis : Python 3, PostgreSQL, Java, Anypoint Studio (Mule), Node.js, ActiveMQ.

1. **Bases PostgreSQL** : crée `db_pawmatch` et `db_adoptants`. Les tables sont créées automatiquement au lancement.
2. **Services Python** (un terminal chacun) :
   ```bash
   cd serviceAnimaux
   pip install fastapi uvicorn sqlalchemy psycopg2-binary
   uvicorn main:app --port 8000
   ```
   puis la même chose dans `ServiceAdoptants` avec `--port 8001` (et `python seed.py` pour les données de départ).
3. **Service SOAP** : importe `CompatibiliteWS` dans Eclipse et déploie-le sur un serveur d'applications (port 8090).
4. **ESB** : importe `ESB` dans Anypoint Studio et lance l'application (port 4000).
5. **Consumer** : `cd consumer`, `npm install`, `npm start`.

## Auteure

**Eya Benali**
