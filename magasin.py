from abc import ABC,abstractmethod
import threading
# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================
class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            nouvelle = super().__new__(cls)
            cls._instance = nouvelle
            cls._instance.ventes = []
            cls._lock = threading.Lock()
        return cls._instance    




    def enregistrer_vente(self, employe_nom: str, montant: float, categorie: str) -> None:
        self.ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self.ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    def historique(self) -> list:
        return list(self.ventes)


# ============================================================
# Employe
# ============================================================
class ComposantVente(ABC):
    def __init__(self, nom: str):
        self._nom = nom

    @abstractmethod
    def ventes_totales(self) -> float:
        pass
    @abstractmethod
    def ventes_totales(self) -> float:
        pass
    @abstractmethod
    def nombre_transactions(self) -> int:
        pass
    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass

    @property
    def nom(self) -> str:
        return self._nom

class Feuille(ComposantVente):
    pass
class Employe(Feuille):
    def __init__(self, nom: str):
        super().__init__(nom)



    def ventes_totales(self) -> float:
        total = 0.0
        for v in RegistreVentes().historique():
            if v["employe"] == self._nom:
                total += v["montant"]
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for v in RegistreVentes().historique():
            if v["employe"] == self._nom:
                count += 1
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================
class Composite(ComposantVente):
    @abstractmethod
    def ajouter(self, employe: Employe) -> None:
        pass

class Succursale(Composite):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._employes = []


    def ajouter(self, employe: Employe) -> None:
        self._employes.append(employe)

    def ventes_totales(self) -> float:
        total = 0.0
        for e in self._employes:
            total += e.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for e in self._employes:
            count += e.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._employes:
            e.afficher(indent + 1)


# ============================================================
# Region
# ============================================================

class Region(Composite):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._succursales = []

    

    def ajouter(self, succursale: Succursale) -> None:
        self._succursales.append(succursale)

    def ventes_totales(self) -> float:
        total = 0.0
        for s in self._succursales:
            total += s.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for s in self._succursales:
            count += s.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for s in self._succursales:
            s.afficher(indent + 1)


# ============================================================
# Compagnie
# ============================================================

class Compagnie(Composite):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._regions = []

    

    def ajouter(self, region: Region) -> None:
        self._regions.append(region)

    def ventes_totales(self) -> float:
        total = 0.0
        for r in self._regions:
            total += r.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for r in self._regions:
            count += r.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._regions:
            r.afficher(indent + 1)


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    RegistreVentes().enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    RegistreVentes().enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    RegistreVentes().enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    RegistreVentes().enregistrer_vente("Carol", 44.00, "Jeux de société")
    RegistreVentes().enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {RegistreVentes().total_par_categorie()}")
