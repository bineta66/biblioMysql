from db import get_connection
from factory import DocumentFactory

class Bibliothecaire:

    def ajouter_document(self, document):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                document.save(cursor)
                conn.commit()
                print(f"{document.titre} ajouté avec succès")
        finally:
            conn.close()

    def ajouter_adherent(self, nom):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("INSERT INTO Adherent (nom) VALUES (%s)", (nom,))
                conn.commit()
        finally:
            conn.close()

    def lister_documents(self):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Document")
                rows = cursor.fetchall()

                print("\nCatalogue :")
                for row in rows:
                    dispo = "Disponible" if row['disponible'] else "Emprunté"
                    print(f"{row['id']} - {row['titre']} ({row['type_document']}) - {dispo}")
        finally:
            conn.close()

   
    def get_document_by_id(self, doc_id):
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Document WHERE id=%s", (doc_id,))
                doc = cursor.fetchone()

                if not doc:
                    return None

                type_doc = doc['type_document']

                cursor.execute(f"SELECT * FROM {type_doc} WHERE id=%s", (doc_id,))
                specific = cursor.fetchone()

                return DocumentFactory.create(
                    type_doc,
                    doc['id'],
                    doc['titre'],
                    *[v for k, v in specific.items() if k != 'id'],
                    doc['disponible']
                )
        finally:
            conn.close()

    def trouverAdherent(self, nom):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id FROM Adherent WHERE nom=%s", (nom,))
                res = cursor.fetchone()
                return res[0] if res else None
        finally:
            conn.close()