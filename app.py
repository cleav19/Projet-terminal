from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime

# Initialisation de l'application Flask
app = Flask(__name__)

# Configuration de l'application et de la base de données
app.config['SECRET_KEY'] = 'votre_cle_secrete'  # Clé secrète pour sécuriser les sessions
BASE_DIR = os.path.abspath(os.path.dirname(__file__))  # Répertoire de base du projet
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'database.db')  # Chemin de la base SQLite
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Désactiver les notifications inutiles

# Initialisation de SQLAlchemy pour gérer la base de données
db = SQLAlchemy(app)

# Modèle pour les utilisateurs
class Utilisateur(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Identifiant unique
    carte_id = db.Column(db.String(6), unique=True, nullable=False)  # ID de la carte (unique)
    password_hash = db.Column(db.String(128), nullable=False)  # Hachage du mot de passe

# Modèle pour les repas annulés
class RepasAnnule(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Identifiant unique
    carte_id = db.Column(db.String(6), nullable=False)  # ID de la carte associée
    jour = db.Column(db.String(10), nullable=False)  # Date du repas annulé
    date_annulation = db.Column(db.DateTime, nullable=False)  # Date et heure de l'annulation

# Route principale (page d'accueil)
@app.route('/')
def index():
    return render_template('index.html')  # Affiche la page d'accueil

# Vérification de l'existence d'une carte
@app.route('/verifier_carte', methods=['POST'])
def verifier_carte():
    carte_id = request.form['carte_id']  # Récupère l'ID de la carte depuis le formulaire
    utilisateur = Utilisateur.query.filter_by(carte_id=carte_id).first()  # Recherche l'utilisateur
    if utilisateur:
        return redirect(url_for('connexion', carte_id=carte_id))  # Redirige vers la page de connexion
    else:
        flash("Carte inexistante. Veuillez contacter l'administration.", "error")  # Message d'erreur
        return redirect(url_for('index'))

# Connexion d'un utilisateur
@app.route('/connexion/<carte_id>', methods=['GET', 'POST'])
def connexion(carte_id):
    if request.method == 'POST':  # Si le formulaire est soumis
        password = request.form['password']  # Récupère le mot de passe
        utilisateur = Utilisateur.query.filter_by(carte_id=carte_id).first()  # Recherche l'utilisateur
        if utilisateur:
            if check_password_hash(utilisateur.password_hash, password):  # Vérifie le mot de passe
                flash('Connexion réussie', 'success')  # Message de succès
                return redirect(url_for('tableau_de_bord', carte_id=carte_id))  # Redirige vers le tableau de bord
            else:
                flash('Mot de passe incorrect', 'error')  # Message d'erreur
        else:
            flash('Carte de cantine inexistante', 'error')  # Message d'erreur
    return render_template('login.html', carte_id=carte_id)  # Affiche la page de connexion

# Inscription d'un nouvel utilisateur
@app.route('/inscription/<carte_id>', methods=['GET', 'POST'])
def inscription(carte_id):
    if request.method == 'POST':  # Si le formulaire est soumis
        password = request.form['password']  # Récupère le mot de passe
        password_hash = generate_password_hash(password)  # Hache le mot de passe
        nouvel_utilisateur = Utilisateur(carte_id=carte_id, password_hash=password_hash)  # Crée un nouvel utilisateur
        db.session.add(nouvel_utilisateur)  # Ajoute l'utilisateur à la base
        db.session.commit()  # Sauvegarde les modifications
        return redirect(url_for('tableau_de_bord', carte_id=carte_id))  # Redirige vers le tableau de bord
    return render_template('register.html', carte_id=carte_id)  # Affiche la page d'inscription

# Tableau de bord pour gérer les repas annulés
@app.route('/tableau_de_bord/<carte_id>', methods=['GET', 'POST'])
def tableau_de_bord(carte_id):
    if request.method == 'POST':  # Si un repas est annulé
        jour = request.form['day']  # Récupère la date du repas
        date_obj = datetime.strptime(jour, '%d/%m/%Y')  # Convertit la date en objet datetime
        date_annulation = datetime.utcnow()  # Date et heure actuelles
        nouvelle_annulation = RepasAnnule(carte_id=carte_id, jour=date_obj.strftime('%d/%m/%Y'), date_annulation=date_annulation)
        db.session.add(nouvelle_annulation)  # Ajoute l'annulation à la base
        db.session.commit()  # Sauvegarde les modifications
        flash('Repas annulé avec succès', 'success')  # Message de succès
    cancellations = RepasAnnule.query.filter_by(carte_id=carte_id).order_by(RepasAnnule.date_annulation.desc()).all()  # Récupère les repas annulés
    return render_template('dashboard.html', carte_id=carte_id, cancellations=cancellations)  # Affiche le tableau de bord

# Annulation d'un repas
@app.route('/annuler_repas/<carte_id>', methods=['POST'])
def annuler_repas(carte_id):
    jour = request.form['day']  # Récupère la date du repas
    date_obj = datetime.strptime(jour, '%d/%m/%Y')  # Convertit la date en objet datetime
    date_annulation = datetime.utcnow()  # Date et heure actuelles
    nouvelle_annulation = RepasAnnule(carte_id=carte_id, jour=date_obj.strftime('%d/%m/%Y'), date_annulation=date_annulation)
    db.session.add(nouvelle_annulation)  # Ajoute l'annulation à la base
    db.session.commit()  # Sauvegarde les modifications
    flash('Repas annulé avec succès', 'success')  # Message de succès
    return redirect(url_for('tableau_de_bord', carte_id=carte_id))  # Redirige vers le tableau de bord

# Suppression d'une annulation
@app.route('/supprimer_annulation/<int:annulation_id>/<carte_id>', methods=['POST'])
def supprimer_annulation(annulation_id, carte_id):
    annulation = RepasAnnule.query.filter_by(id=annulation_id, carte_id=carte_id).first()  # Recherche l'annulation
    if annulation:
        db.session.delete(annulation)  # Supprime l'annulation
        db.session.commit()  # Sauvegarde les modifications
        flash('Annulation supprimée avec succès', 'success')  # Message de succès
    else:
        flash('Annulation introuvable', 'error')  # Message d'erreur
    return redirect(url_for('tableau_de_bord', carte_id=carte_id))  # Redirige vers le tableau de bord

# Création de la base de données au démarrage
with app.app_context():
    if not os.path.exists(os.path.join(BASE_DIR, 'database.db')):  # Vérifie si la base existe
        db.create_all()  # Crée la base de données
        print("✅ Base de données créée avec succès !")
    else:
        print("✅ Base de données déjà existante.")

# Lancement de l'application
if __name__ == '__main__':
    with app.app_context():
        utilisateurs = Utilisateur.query.all()  # Récupère tous les utilisateurs
        repas_annules = RepasAnnule.query.all()  # Récupère tous les repas annulés
        print(f"📌 Utilisateurs enregistrés : {len(utilisateurs)}")
        print(f"📌 Repas annulés : {len(repas_annules)}")
    app.run(host="0.0.0.0", port=5000, debug=True)  # Démarre le serveur Flask