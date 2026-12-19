from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        # Verification simple : le montant doit etre positif
        if montant <= 0:
            raise ValueError("Le montant doit etre strictement positif.")
        self._montant = float(montant)

    @abstractmethod
    def payer(self):
        # Methode abstraite a implementer dans chaque sous-classe
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not self._valider_numero(numero):
            raise ValueError("Numero de carte invalide.")
        if len(str(cvv)) not in (3, 4) or not str(cvv).isdigit():
            raise ValueError("Code CVV invalide.")
        self._numero = str(numero)
        self._cvv = str(cvv)

    def _valider_numero(self, numero):
        # Verification de base (chiffres uniquement et algorithme de Luhn simplifie)
        chiffres = [int(c) for c in str(numero) if c.isdigit()]
        if len(chiffres) < 13:
            return False
        somme = 0
        parite = len(chiffres) % 2
        for i, c in enumerate(chiffres):
            if i % 2 == parite:
                c *= 2
                if c > 9:
                    c -= 9
            somme += c
        return somme % 10 == 0

    def payer(self):
        # Masque le debut du numero pour la securite
        masque = "*" * (len(self._numero) - 4) + self._numero[-4:]
        return f"Paiement Carte Bancaire ({masque}) de {self._montant:.2f} EUR confirme."


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Adresse e-mail PayPal invalide.")
        self._email = email
        self._token = token

    def payer(self):
        return f"Paiement PayPal ({self._email}) de {self._montant:.2f} EUR confirme."


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        if not wallet_id:
            raise ValueError("Identifiant de portefeuille requis.")
        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self):
        return f"Paiement Crypto ({self._reseau} - {self._wallet_id}) de {self._montant:.2f} EUR confirme."


def traiter_paiements(liste):
    # Polymorphisme pur : aucun isinstance(), on appelle juste payer()
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":
    # Creation d'au moins deux instances de chaque type (numeros de test Luhn valides)
    transactions = [
        CarteBancaire(49.99, "4532015112830366", "123"),
        CarteBancaire(120.00, "4916789012345674", "456"),
        PayPal(15.50, "alice@exemple.com", "tok_abc123"),
        PayPal(89.00, "bob@exemple.com", "tok_xyz789"),
        Crypto(250.00, "0xA1B2C3D4", "eth"),
        Crypto(500.00, "1BoatSLRHtKNngkdXEeobR76b53LETtpyT", "btc")
    ]

    traiter_paiements(transactions)