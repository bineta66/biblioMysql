from bibliothecaire import Bibliothecaire
from documents import Livre, Magazine

class ProgrammePrincipale:

    def saisie_int(self, prompt):
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print("Nombre invalide")

    def saisie_non_vide(self, prompt):
        while True:
            texte = input(prompt).strip()
            if texte:
                return texte
            print("Champ vide")

    def menu(self):
        bib = Bibliothecaire()

        while True:
            print("\n====== MENU ======")
            print("1. Ajouter Document")
            print("2. Ajouter Adhérent")
            print("3. Emprunter")
            print("4. Retourner")
            print("5. Catalogue")
            print("6. Quitter")

            choix = self.saisie_int("Choix : ")

            match choix:

               
                case 1:
                    print("\nType de document :")
                    print("1. Livre")
                    print("2. Magazine")

                    type_doc = self.saisie_int("Choix type : ")
                    titre = self.saisie_non_vide("Titre : ")

                    if type_doc == 1:
                        auteur = self.saisie_non_vide("Auteur : ")
                        document = Livre(None, titre, auteur)

                    elif type_doc == 2:
                        numero = self.saisie_int("Numéro : ")
                        document = Magazine(None, titre, numero)

                    else:
                        print("Type invalide")
                        continue

                 
                    bib.ajouter_document(document)

             
                case 2:
                    nom = self.saisie_non_vide("Nom : ")
                    bib.ajouter_adherent(nom)

             
                case 3:
                    nom = self.saisie_non_vide("Nom adhérent : ")
                    id_adh = bib.trouverAdherent(nom)

                    if not id_adh:
                        print("Introuvable")
                        continue

                    bib.lister_documents()
                    doc_id = self.saisie_int("ID doc : ")

                    doc = bib.get_document_by_id(doc_id)
                    if doc:
                        doc.emprunter(id_adh)

            
                case 4:
                    bib.lister_documents()
                    doc_id = self.saisie_int("ID doc : ")

                    doc = bib.get_document_by_id(doc_id)
                    if doc:
                        doc.retourner()

                
                case 5:
                    bib.lister_documents()

                case 6:
                    print("Au revoir")
                    break


programme = ProgrammePrincipale()
programme.menu()