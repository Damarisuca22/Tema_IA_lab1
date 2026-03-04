from util.calcule import distanta_manhattan_manual
from scipy.spatial.distance import cityblock

def incarca_vectori(nume_fisier):
    # Citim direct liniile și le transformăm în liste de float-uri într-o singură linie
    with open(nume_fisier, 'r') as f:
        return [[float(x) for x in linie.split()] for linie in f]

if __name__ == "__main__":
    try:
        # Folosim "unpacking" direct pe rezultatul funcției
        X, Y = incarca_vectori("date.txt")
        
        print(f"Vector X: {X}\nVector Y: {Y}")
        print(f"Manual: {distanta_manhattan_manual(X, Y)}")
        print(f"Scipy:  {cityblock(X, Y)}")
        
    except (FileNotFoundError, ValueError):
        print("Eroare: Verifică dacă date.txt există și conține doar numere!")