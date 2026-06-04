from main import Comptebancaire, CompteEpargne

# Exemple
c1 = CompteEpargne('Mel', 800)

c1.depot(200)
c1.capitalisation(12)
c1.afficher()