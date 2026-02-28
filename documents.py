from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from db import get_connection

class Document(ABC):
    def __init__(self, id, titre, disponible=True):
        self.id = id
        self.titre = titre
        self._disponible = disponible

    @property
    def disponible(self):
        return self._disponible

    def changeEtat(self, etat: bool):
        self._disponible = etat

    @abstractmethod
    def emprunter(self, id_adherent):
        pass

    @abstractmethod
    def retourner(self):
        pass


class Livre(Document):
    def __init__(self, id, titre, auteur, disponible=True):
        super().__init__(id, titre, disponible)
        self.auteur = auteur

    def emprunter(self, id_adherent):
        if not self.disponible:
            print(" Livre déjà emprunté")
            return

        self.changeEtat(False)
        date_emprunt = datetime.now()
        date_retour = date_emprunt + timedelta(days=7)

       
        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "INSERT INTO Emprunt (id_adherent, id_document, date_emprunt, date_retour) VALUES (%s,%s,%s,%s)",
                    (id_adherent, self.id, date_emprunt, date_retour)
                )
                cursor.execute("UPDATE Document SET disponible=0 WHERE id=%s", (self.id,))
                conn.commit()
            print(f"Livre '{self.titre}' emprunté  le {date_emprunt}  (retour le {date_retour.date()})")
        finally:
            conn.close()

    def retourner(self):
        if self.disponible:
            print("Livre déjà disponible")
            return

        self.changeEtat(True)

        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT id FROM Emprunt WHERE id_document=%s AND date_retour >= NOW() ORDER BY date_emprunt DESC LIMIT 1",
                    (self.id,)
                )
                emprunt = cursor.fetchone()
                if emprunt:
                    cursor.execute(
                        "UPDATE Emprunt SET date_retour=%s WHERE id=%s",
                        (datetime.now(), emprunt['id'])
                    )
                    cursor.execute("UPDATE Document SET disponible=1 WHERE id=%s", (self.id,))
                    conn.commit()
                    print(f"Livre '{self.titre}' retourné")
        finally:
            conn.close()


class Magazine(Document):
    def __init__(self, id, titre, numero, disponible=True):
        super().__init__(id, titre, disponible)
        self.numero = numero

    def emprunter(self, id_adherent):
        if not self.disponible:
            print("Magazine déjà emprunté")
            return

        self.changeEtat(False)
        date_emprunt = datetime.now()
        date_retour = date_emprunt + timedelta(days=7)

        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "INSERT INTO Emprunt (id_adherent, id_document, date_emprunt, date_retour) VALUES (%s,%s,%s,%s)",
                    (id_adherent, self.id, date_emprunt, date_retour)
                )
                cursor.execute("UPDATE Document SET disponible=0 WHERE id=%s", (self.id,))
                conn.commit()
            print(f"Magazine '{self.titre}' emprunté (retour le {date_retour.date()})")
        finally:
            conn.close()

    def retourner(self):
        if self.disponible:
            print("Magazine déjà disponible")
            return

        self.changeEtat(True)

        conn = get_connection()
        try:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT id FROM Emprunt WHERE id_document=%s AND date_retour >= NOW() ORDER BY date_emprunt DESC LIMIT 1",
                    (self.id,)
                )
                emprunt = cursor.fetchone()
                if emprunt:
                    cursor.execute(
                        "UPDATE Emprunt SET date_retour=%s WHERE id=%s",
                        (datetime.now(), emprunt['id'])
                    )
                    cursor.execute("UPDATE Document SET disponible=1 WHERE id=%s", (self.id,))
                    conn.commit()
                    print(f"Magazine '{self.titre}' retourné")
        finally:
            conn.close()