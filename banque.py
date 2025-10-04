import tkinter as tk

class CompteBancaireApp:
    def __init__(self, root):
        self.solde = 0

        root.title("Gestion Compte Bancaire")
        root.geometry("350x250")

        self.label_message = tk.Label(root, text="Bienvenue dans votre banque", font=("Arial", 12))
        self.label_message.pack(pady=10)

        self.entry_montant = tk.Entry(root, width=15)
        self.entry_montant.pack(pady=5)

        btn_deposer = tk.Button(root, text="Déposer", command=self.deposer, width=15)
        btn_deposer.pack(pady=5)

        btn_retirer = tk.Button(root, text="Retirer", command=self.retirer, width=15)
        btn_retirer.pack(pady=5)

        btn_afficher = tk.Button(root, text="Afficher solde", command=self.afficher_solde, width=15)
        btn_afficher.pack(pady=5)

    def deposer(self):
        try:
            montant = float(self.entry_montant.get())
            if montant > 0:
                self.solde += montant
                self.label_message.config(text=f"{montant} DT déposés avec succès.")
            else:
                self.label_message.config(text="Montant invalide.")
        except ValueError:
            self.label_message.config(text="Veuillez entrer un nombre.")

    def retirer(self):
        try:
            montant = float(self.entry_montant.get())
            if montant <= 0:
                self.label_message.config(text="Montant invalide.")
            elif montant > self.solde:
                self.label_message.config(text="Fonds insuffisants.")
            else:
                self.solde -= montant
                self.label_message.config(text=f"{montant} DT retirés avec succès.")
        except ValueError:
            self.label_message.config(text="Veuillez entrer un nombre.")

    def afficher_solde(self):
        self.label_message.config(text=f"Solde actuel : {self.solde} DT")


if __name__ == "__main__":
    root = tk.Tk()
    app = CompteBancaireApp(root)
    root.mainloop()
