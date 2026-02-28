Bibliothèque MySQL en Python
1. Présentation

Ce projet est une application de gestion de bibliothèque développée en Python avec une base de données MySQL.
Il permet de gérer :

Les livres et magazines

Les adhérents

Les emprunts et retours

L’historique des opérations

Le projet utilise une architecture modulaire, où chaque module a sa responsabilité :

db.py : connexion à la base MySQL

documents.py : classes abstraites et concrètes (Livre, Magazine)

bibliothecaire.py : gestion des ajouts, recherches et historique

main.py : menu interactif avec saisie sécurisée

Chaque opération ouvre et ferme sa connexion à la base automatiquement pour éviter les fuites de ressources.

2. Fonctionnalités
Gestion des documents

Ajouter un livre ou un magazine

Emprunter un document

Retourner un document

Vérifier la disponibilité

Gestion des adhérents

Ajouter un adhérent

Rechercher un adhérent par nom

Historique

Voir l’historique global de tous les emprunts et retours

Voir l’historique d’un adhérent

Menu interactif sécurisé

Contrôle de saisie pour tous les champs (titre, auteur, numéro, ID, choix menu)

Utilisation de match-case pour un menu moderne et lisible

3. Prérequis

Python 3.10+ (pour match-case)

MySQL 

Module Python mysql-connector-python

Installer le module MySQL :

pip install mysql-connector-python
4. Installation

Cloner le projet :

git clone <lien_du_projet>
cd biblioMysql

Créer un environnement virtuel :

python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

Installer les dépendances :

pip install -r requirements.txt   

Créer la base de données MySQL :

CREATE DATABASE mediatheque_db;
USE mediatheque_db;

CREATE TABLE Document (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titre VARCHAR(255) NOT NULL,
    type_document ENUM('Livre','Magazine') NOT NULL,
    disponible BOOLEAN DEFAULT 1
);

CREATE TABLE Livre (
    id INT PRIMARY KEY,
    auteur VARCHAR(255),
    FOREIGN KEY (id) REFERENCES Document(id) ON DELETE CASCADE
);

CREATE TABLE Magazine (
    id INT PRIMARY KEY,
    numero INT,
    FOREIGN KEY (id) REFERENCES Document(id) ON DELETE CASCADE
);

CREATE TABLE Adherent (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(255) NOT NULL
);

CREATE TABLE Emprunt (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_adherent INT,
    id_document INT,
    date_emprunt DATETIME,
    date_retour DATETIME,
    FOREIGN KEY (id_adherent) REFERENCES Adherent(id),
    FOREIGN KEY (id_document) REFERENCES Document(id)
);

CREATE TABLE Historique (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_adherent INT,
    id_document INT,
    action ENUM('emprunt','retour'),
    date_action DATETIME,
    FOREIGN KEY (id_adherent) REFERENCES Adherent(id),
    FOREIGN KEY (id_document) REFERENCES Document(id)
);

Configurer db.py avec ton mot de passe MySQL :

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="ton mot de passe",
        database="ta base de donne"
    )
5. Utilisation

Activer l’environnement virtuel :

source venv/bin/activate   # Linux / macOS

Lancer le programme :

python main.py

Suivre le menu interactif :

Saisir le numéro de l’action

Vérifier la saisie pour les titres, numéros et IDs

Exemple d’opérations :

Ajouter un livre : Titre = Python POO, Auteur = Bineta Badiane

Ajouter un magazine : Titre = Science Hebdo, Numéro = 45

Ajouter un adhérent : Nom = Jean Dupont

Emprunter un document : choisir l’ID correspondant

Retourner un document : choisir l’ID correspondant

Consulter l’historique global ou par adhérent

6. Organisation des fichiers
biblioMysql/
- db.py                # Connexion MySQL
- documents.py         # Classes Livre / Magazine
-bibliothecaire.py    # Gestion des documents et historique
- main.py              # Menu interactif principal
- venv/                # Environnement virtuel
- README.md            # Documentation

7. Bonnes pratiques

Chaque transaction ouvre et ferme sa connexion → sécurité et isolation

Contrôle de saisie pour éviter les erreurs utilisateur

Modularité → facile à maintenir et à étendre

Ajouter des tests unitaires si le projet évolue