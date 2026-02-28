from documents import Livre, Magazine
from db import get_connection

class Bibliothecaire:

    def ajouter_livre(self, titre, auteur):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "INSERT INTO Document (titre,type_document,disponible) VALUES (%s,'Livre',1)", 
                    (titre,)
                )
                id_doc = cursor.lastrowid
                cursor.execute(
                    "INSERT INTO Livre (id,auteur) VALUES (%s,%s)", 
                    (id_doc, auteur)
                )
                conn.commit()
                print(f"Livre '{titre}' ajouté")
        finally:
            conn.close()

    def ajouter_magazine(self, titre, numero):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "INSERT INTO Document (titre,type_document,disponible) VALUES (%s,'Magazine',1)", 
                    (titre,)
                )
                id_doc = cursor.lastrowid
                cursor.execute(
                    "INSERT INTO Magazine (id,numero) VALUES (%s,%s)", 
                    (id_doc, numero)
                )
                conn.commit()
                print(f"Magazine '{titre}' ajouté")
        finally:
            conn.close()

    def ajouter_adherent(self, nom):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("INSERT INTO Adherent (nom) VALUES (%s)", (nom,))
                conn.commit()
                print(f" Adhérent '{nom}' ajouté")
        finally:
            conn.close()

    def lister_documents(self):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Document")
                rows = cursor.fetchall()
                print("\n Catalogue des documents :")
                for row in rows:
                    dispo = "Disponible" if row['disponible'] else "Emprunté"
                    print(f"{row['id']}: {row['titre']} ({row['type_document']}) - {dispo}")
        finally:
            conn.close()

    def documentParType(self, doc_id):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Document WHERE id=%s", (doc_id,))
                doc = cursor.fetchone()
                if not doc:
                    return None

                if doc['type_document'] == 'Livre':
                    cursor.execute("SELECT * FROM Livre WHERE id=%s", (doc_id,))
                    livre = cursor.fetchone()
                    d = Livre(livre['id'], doc['titre'], livre['auteur'])
                    d.changeEtat(doc['disponible'])
                    return d
                else:
                    cursor.execute("SELECT * FROM Magazine WHERE id=%s", (doc_id,))
                    mag = cursor.fetchone()
                    d = Magazine(mag['id'], doc['titre'], mag['numero'])
                    d.changeEtat(doc['disponible'])
                    return d
        finally:
            conn.close()

    def trouverAdherent(self, nom):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT id FROM Adherent WHERE nom=%s", (nom,))
                res = cursor.fetchone()
                return res['id'] if res else None
        finally:
            conn.close()

  
    def afficher_historique_global(self):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT h.id, a.nom as adherent, d.titre, h.action, h.date_action
                    FROM Historique h
                    JOIN Adherent a ON h.id_adherent = a.id
                    JOIN Document d ON h.id_document = d.id
                    ORDER BY h.date_action
                """)
                rows = cursor.fetchall()
                print("\ Historique global :")
                for row in rows:
                    print(f"{row['adherent']} | {row['titre']} | {row['action']} | {row['date_action'].strftime('%d/%m/%Y %H:%M')}")
        finally:
            conn.close()

    def afficher_historique_adherent(self, nom_adherent):
        id_adherent = self.trouverAdherent(nom_adherent)
        if not id_adherent:
            print(" Adhérent introuvable")
            return

        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT h.id, d.titre, h.action, h.date_action
                    FROM Historique h
                    JOIN Document d ON h.id_document = d.id
                    WHERE h.id_adherent=%s
                    ORDER BY h.date_action
                """, (id_adherent,))
                rows = cursor.fetchall()
                print(f"\n Historique de {nom_adherent} :")
                for row in rows:
                    print(f"{row['titre']} | {row['action']} | {row['date_action'].strftime('%d/%m/%Y %H:%M')}")
        finally:
            conn.close()