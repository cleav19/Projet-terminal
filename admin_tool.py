import argparse
from getpass import getpass
from werkzeug.security import generate_password_hash
from app import app, db, Utilisateur

def register_card(carte_id, password):
    with app.app_context():
        if Utilisateur.query.filter_by(carte_id=carte_id).first():
            print("Card already exists.")
        else:
            hashed = generate_password_hash(password)
            new_user = Utilisateur(carte_id=carte_id, password_hash=hashed)
            db.session.add(new_user)
            db.session.commit()
            print("Card registered successfully.")

def retrieve_password(carte_id):
    with app.app_context():
        utilisateur = Utilisateur.query.filter_by(carte_id=carte_id).first()
        if utilisateur:
            print("Password hash for card {} is: {}".format(carte_id, utilisateur.password_hash))
        else:
            print("Card not found.")

def delete_card(carte_id):
    with app.app_context():
        utilisateur = Utilisateur.query.filter_by(carte_id=carte_id).first()
        if utilisateur:
            db.session.delete(utilisateur)
            db.session.commit()
            print("Card deleted successfully.")
        else:
            print("Card not found.")

def change_password(carte_id, new_password):
    with app.app_context():
        utilisateur = Utilisateur.query.filter_by(carte_id=carte_id).first()
        if utilisateur:
            utilisateur.password_hash = generate_password_hash(new_password)
            db.session.commit()
            print("Password changed successfully.")
        else:
            print("Card not found.")

def main():
    parser = argparse.ArgumentParser(description="Local admin tool for card management.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    register_parser = subparsers.add_parser("register", help="Register a new card.")
    register_parser.add_argument("carte_id", type=str, help="Card ID")
    register_parser.add_argument("--password", type=str, help="Password (if not provided, you will be prompted)")

    retrieve_parser = subparsers.add_parser("retrieve", help="Retrieve a forgotten password.")
    retrieve_parser.add_argument("carte_id", type=str, help="Card ID")

    delete_parser = subparsers.add_parser("delete", help="Delete a card.")
    delete_parser.add_argument("carte_id", type=str, help="Card ID")

    change_password_parser = subparsers.add_parser("change_password", help="Change the password of an existing card.")
    change_password_parser.add_argument("carte_id", type=str, help="Card ID")
    change_password_parser.add_argument("--new_password", type=str, help="New Password (if not provided, you will be prompted)")

    args = parser.parse_args()

    if args.command == "register":
        password = args.password if args.password else getpass("Enter password: ")
        register_card(args.carte_id, password)
    elif args.command == "retrieve":
        retrieve_password(args.carte_id)
    elif args.command == "delete":
        delete_card(args.carte_id)
    elif args.command == "change_password":
        new_password = args.new_password if args.new_password else getpass("Enter new password: ")
        change_password(args.carte_id, new_password)

if __name__ == "__main__":
    main()

# ------------------------------------------------------------------
# Explication des commandes:
#
# register:
# Description: Enregistrer une nouvelle carte.
# Utilisation: python admin_tool.py register <card_id> [--password <password>]
# Si --password est omis, un mot de passe vous sera demandé.
#
# retrieve:
# Description: Récupérer le hachage du mot de passe stocké pour une carte donnée.
# Utilisation: python admin_tool.py retrieve <card_id>
#
# delete:
# Description: Supprimer une carte existante de la base de données.
# Utilisation: python admin_tool.py delete <card_id>
#
# change_password:
# Description: Modifier le mot de passe d'une carte existante.
# Utilisation: python admin_tool.py change_password <card_id> [--new_password <new_password>]
# Si --new_password est omis, un nouveau mot de passe vous sera demandé.
# -------------------------------------------------------------------