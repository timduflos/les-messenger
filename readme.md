# Messenger

Projet de messagerie en Python pour le cours UE12 P25.

## Description

Application de messagerie en ligne de commande qui permet de :
- Afficher les utilisateurs
- Afficher les groupes de discussion
- Afficher les messages d'un groupe
- Ajouter des utilisateurs et des groupes
- Envoyer des messages

Les donnees sont stockees dans un fichier JSON.

## Lancement

```
python messenger.py
```

On peut specifier un fichier JSON different :

```
python messenger.py --server-file monfichier.json
```

## Structure du projet

- `model.py` : classes User, Channel, Message
- `server.py` : classe Server (chargement et sauvegarde des donnees)
- `client.py` : classe Client (affichage et interactions utilisateur)
- `messenger.py` : point d'entree du programme
- `server.json` : donnees du serveur

## Tests

Lancer les tests avec pytest :

```
python -m pytest
```
