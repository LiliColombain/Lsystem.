class Maillon:
    def __init__(self, elt):
        self.valeur = elt
        self.suivant = None
        
class Pile:
    def __init__(self):
        self.premier = None
        
    def est_vide(self):
        return self.premier == None
    
    def empiler(self, elt):
        m = Maillon(elt)
        m.suivant = self.premier
        self.premier = m
        
    def depiler(self):
        assert not self.est_vide(), "Attention, pile vide"
        elt = self.premier.valeur
        self.premier = self.premier.suivant
        return elt
    
    def sommet(self):
        assert not self.est_vide(), "Attention, pile vide"
        return self.premier.valeur
