
# Une classe permettant d'instancier le nom et le solde d'une personne
class Comptebancaire:
    def __init__(self, nom='Dupont', solde=1000):
        self.nom = nom
        self.solde = solde
    
    # Deposer de l'argent
    def depot(self, somme):
        self.solde += somme
    
    # Retirer de l'argent
    def retrait(self, somme):
        self.solde -= somme

    # Afficher le nom et le solde
    def afficher(self):
        print(f'Le solde de {self.nom} est de {self.solde} $.')

# Compte Epargne
class CompteEpargne(Comptebancaire):
    def __init__(self, nom='Dupont', solde=1000):
        super().__init__(nom, solde)
        self.taux = .3
    
    def capitalisation(self, n):
        print(f'Capitalisation sur {n} mois au taux mensuel de {self.taux} %.')
        self.solde *= (1 + self.taux / 100) ** n
    
    def changerTaux(self, taux):
        self.taux = taux

