from abc import ABC, abstractmethod
import math


class ColorMixin:
    # Mixin pour ajouter une couleur a n'importe quelle forme
    def __init__(self, couleur="transparent", **kwargs):
        super().__init__(**kwargs)
        self.couleur = couleur

    def info_couleur(self):
        return f"couleur : {self.couleur}"


class Forme(ABC):
    @abstractmethod
    def aire(self):
        # Methode abstraite que chaque sous-classe doit implementer
        pass

    def __str__(self):
        # Affichage commun utilisant le polymorphisme de aire()
        nom_classe = type(self).__name__
        texte = f"{nom_classe} | aire = {self.aire():.2f}"
        if hasattr(self, "couleur"):
            texte += f" | {self.info_couleur()}"
        return texte


class Cercle(ColorMixin, Forme):
    def __init__(self, rayon, couleur="bleu"):
        super().__init__(couleur=couleur)
        self.rayon = rayon

    def aire(self):
        # Calcul de l'aire d'un cercle
        return math.pi * (self.rayon ** 2)


class Rectangle(ColorMixin, Forme):
    def __init__(self, largeur, hauteur, couleur="rouge"):
        super().__init__(couleur=couleur)
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        # Calcul de l'aire d'un rectangle
        return self.largeur * self.hauteur


class Carre(Rectangle):
    def __init__(self, cote, couleur="vert"):
        # Un carre est un rectangle avec largeur == hauteur
        super().__init__(largeur=cote, hauteur=cote, couleur=couleur)


class Triangle(ColorMixin, Forme):
    def __init__(self, base, hauteur, couleur="jaune"):
        super().__init__(couleur=couleur)
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        # Calcul de l'aire d'un triangle
        return (self.base * self.hauteur) / 2


if __name__ == "__main__":
    # Collection heterogene de formes
    mes_formes = [
        Cercle(3, "bleu"),
        Rectangle(4, 5, "rouge"),
        Carre(4, "vert"),
        Triangle(6, 2, "jaune")
    ]

    # Parcours polymorphique
    for figure in mes_formes:
        print(figure)