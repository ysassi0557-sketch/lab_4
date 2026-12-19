class Animal:
    def parler(self):
        # Methode a redefinir obligatoirement dans les classes filles
        raise NotImplementedError("La methode parler() doit etre redefinie.")


class Chien(Animal):
    def parler(self):
        # Retourne le cri du chien
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        # Retourne le cri du chat
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        # Retourne le cri de la vache (extension)
        return "Meuh !"


class Robot:
    # Duck typing : ne herite pas de Animal mais possede la methode parler()
    def parler(self):
        return "Bip boup !"


def faire_parler(entite):
    # Fonction polymorphique : appelle parler() sans connaitre le type exact
    print(entite.parler())


if __name__ == "__main__":
    # Collection heterogene contenant des animaux et un robot
    participants = [
        Chien(),
        Chat(),
        Vache(),
        Robot(),
        Chien()
    ]

    # Parcours et appel de la meme interface pour chaque objet
    for element in participants:
        faire_parler(element)