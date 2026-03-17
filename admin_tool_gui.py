import tkinter as tk
from tkinter import messagebox
from getpass import getpass
from admin_tool import register_card, retrieve_password, delete_card, change_password

def register():
    carte_id = entry_carte_id.get()
    password = entry_password.get()
    if not carte_id or not password:
        messagebox.showerror("Erreur", "Veuillez entrer l'ID de la carte et le mot de passe.")
        return
    register_card(carte_id, password)
    messagebox.showinfo("Succès", "Carte enregistrée avec succès.")

def retrieve():
    carte_id = entry_carte_id.get()
    if not carte_id:
        messagebox.showerror("Erreur", "Veuillez entrer l'ID de la carte.")
        return
    retrieve_password(carte_id)

def delete():
    carte_id = entry_carte_id.get()
    if not carte_id:
        messagebox.showerror("Erreur", "Veuillez entrer l'ID de la carte.")
        return
    delete_card(carte_id)
    messagebox.showinfo("Succès", "Carte supprimée avec succès.")

def change_password_gui():
    carte_id = entry_carte_id.get()
    new_password = entry_new_password.get()
    if not carte_id or not new_password:
        messagebox.showerror("Erreur", "Veuillez entrer l'ID de la carte et le nouveau mot de passe.")
        return
    change_password(carte_id, new_password)
    messagebox.showinfo("Succès", "Mot de passe changé avec succès.")

# Création de la fenêtre principale
root = tk.Tk()
root.title("Admin Tool")

# Création des widgets
label_carte_id = tk.Label(root, text="ID de la carte:")
label_carte_id.grid(row=0, column=0, padx=10, pady=10)
entry_carte_id = tk.Entry(root)
entry_carte_id.grid(row=0, column=1, padx=10, pady=10)

label_password = tk.Label(root, text="Mot de passe:")
label_password.grid(row=1, column=0, padx=10, pady=10)
entry_password = tk.Entry(root, show="*")
entry_password.grid(row=1, column=1, padx=10, pady=10)

label_new_password = tk.Label(root, text="Nouveau mot de passe:")
label_new_password.grid(row=2, column=0, padx=10, pady=10)
entry_new_password = tk.Entry(root, show="*")
entry_new_password.grid(row=2, column=1, padx=10, pady=10)

button_register = tk.Button(root, text="Enregistrer", command=register)
button_register.grid(row=3, column=0, padx=10, pady=10)

button_retrieve = tk.Button(root, text="Récupérer", command=retrieve)
button_retrieve.grid(row=3, column=1, padx=10, pady=10)

button_delete = tk.Button(root, text="Supprimer", command=delete)
button_delete.grid(row=4, column=0, padx=10, pady=10)

button_change_password = tk.Button(root, text="Changer mot de passe", command=change_password_gui)
button_change_password.grid(row=4, column=1, padx=10, pady=10)

# Lancement de la boucle principale
root.mainloop()