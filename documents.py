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

    def _set_disponible(self, etat):
        self._disponible = etat

    @abstractmethod
    def save(self, cursor):
        pass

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

    def save(self, cursor):
        cursor.execute(
            "INSERT INTO Document (titre,type_document,disponible) VALUES (%s,'Livre',1)",
            (self.titre,)
        )
        self.id = cursor.lastrowid

        cursor.execute(
            "INSERT INTO Livre (id,auteur) VALUES (%s,%s)",
            (self.id, self.auteur)
        )

    def emprunter(self, id_adherent):
        if not self.disponible:
            print("Livre déjà emprunté")
            return

        self._set_disponible(False)

        date_emprunt = datetime.now()
        date_retour = date_emprunt + timedelta(days=7)

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Emprunt VALUES (NULL,%s,%s,%s,%s)",
                    (id_adherent, self.id, date_emprunt, date_retour)
                )
                cursor.execute(
                    "UPDATE Document SET disponible=0 WHERE id=%s",
                    (self.id,)
                )
                conn.commit()
        finally:
            conn.close()

        print(f"Livre '{self.titre}' emprunté")

    def retourner(self):
        if self.disponible:
            print("Livre déjà disponible")
            return

        self._set_disponible(True)

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "UPDATE Document SET disponible=1 WHERE id=%s",
                    (self.id,)
                )
                conn.commit()
        finally:
            conn.close()

        print(f"Livre '{self.titre}' retourné")




class Magazine(Document):
    def __init__(self, id, titre, numero, disponible=True):
        super().__init__(id, titre, disponible)
        self.numero = numero

    def save(self, cursor):
        cursor.execute(
            "INSERT INTO Document (titre,type_document,disponible) VALUES (%s,'Magazine',1)",
            (self.titre,)
        )
        self.id = cursor.lastrowid

        cursor.execute(
            "INSERT INTO Magazine (id,numero) VALUES (%s,%s)",
            (self.id, self.numero)
        )

    def emprunter(self, id_adherent):
        if not self.disponible:
            print("Magazine déjà emprunté")
            return

        self._set_disponible(False)

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Emprunt VALUES (NULL,%s,%s,NOW(),DATE_ADD(NOW(), INTERVAL 7 DAY))",
                    (id_adherent, self.id)
                )
                cursor.execute(
                    "UPDATE Document SET disponible=0 WHERE id=%s",
                    (self.id,)
                )
                conn.commit()
        finally:
            conn.close()

        print(f"Magazine '{self.titre}' emprunté")

    def retourner(self):
        if self.disponible:
            print("Magazine déjà disponible")
            return

        self._set_disponible(True)

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "UPDATE Document SET disponible=1 WHERE id=%s",
                    (self.id,)
                )
                conn.commit()
        finally:
            conn.close()

        print(f"Magazine '{self.titre}' retourné")