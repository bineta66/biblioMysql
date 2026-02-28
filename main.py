from bibliothecaire import Bibliothecaire

class ProgrammePrincipale:
   
    def saisie_int(self, prompt):
        while True:
            try:
                valeur = int(input(prompt))
                return valeur
            except ValueError:
                print("Veuillez saisir un nombre entier valide.")

    def saisie_non_vide(self, prompt):
        while True:
            texte = input(prompt).strip()
            if texte:
                return texte
            else:
                print("La saisie ne peut pas être vide.")

    def menu(self):
        bib = Bibliothecaire()

        while True:
            print("\n====== MENU ======")
            print("1. Ajouter Livre")
            print("2. Ajouter Magazine")
            print("3. Ajouter Adhérent")
            print("4. Emprunter Document")
            print("5. Retourner Document")
            print("6. Voir catalogue")
            print("7. Historique global")
            print("8. Historique par adhérent")
            print("9. Quitter")

            choix = self.saisie_int("Choix : ")

            match choix:
                case 1:  
                    titre = self.saisie_non_vide("Titre du livre : ")
                    auteur = self.saisie_non_vide("Auteur : ")
                    bib.ajouter_livre(titre, auteur)

                case 2:  
                    titre = self.saisie_non_vide("Titre du magazine : ")
                    numero = self.saisie_int("Numéro du magazine : ")
                    bib.ajouter_magazine(titre, numero)

                case 3: 
                    nom = self.saisie_non_vide("Nom de l'adhérent : ")
                    bib.ajouter_adherent(nom)

                case 4:  
                    nom = self.saisie_non_vide("Nom adhérent : ")
                    id_adherent = bib.get_adherent_id(nom)
                    if not id_adherent:
                        print("Adhérent introuvable")
                        continue

                    bib.lister_documents()
                    doc_id = self.saisie_int("ID du document à emprunter : ")
                    doc = bib.get_document_by_id(doc_id)
                    if doc:
                        doc.emprunter(id_adherent)
                    else:
                        print("Document introuvable")

                case 5: 
                    bib.lister_documents()
                    doc_id = self.saisie_int("ID du document à retourner : ")
                    doc = bib.get_document_by_id(doc_id)
                    if doc:
                        doc.retourner()
                    else:
                        print("Document introuvable")

                case 6: 
                    bib.lister_documents()

                case 7: 
                    bib.afficher_historique_global()

                case 8:  
                    nom = self.saisie_non_vide("Nom adhérent : ")
                    bib.afficher_historique_adherent(nom)

                case 9:  
                    print("Au revoir ")
                    break

                case _:  
                    print("Choix invalide. Veuillez recommencer.")



programme = ProgrammePrincipale()
programme.menu()