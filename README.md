# Plateforme Services à Domicile

Plateforme web pour une société de prestation de services (ménage, cuisine, repassage, entretien, etc.) : digitalisation des services, devis personnalisés, gestion des commandes et espace admin.

## Stack

- **Backend** : Python / Django + Django REST Framework + Simple JWT
- **Frontend** : React (Vite) + TypeScript + TailwindCSS + Axios
- **Base de données** : PostgreSQL

## Structure du projet

```
testprojet/
├── backend/                 # API Django
│   ├── config/               # Settings, URLs, WSGI
│   ├── users/               # Auth, profils, rôles
│   ├── services/            # Catégories, services (CRUD)
│   ├── quotes/              # Devis personnalisés
│   ├── orders/              # Commandes (création depuis devis)
│   ├── payments/            # Paiements (Stripe / à domicile)
│   ├── reviews/             # Avis et notations
│   ├── dashboard/           # Stats admin (graphiques)
│   ├── requirements.txt
│   └── manage.py
├── frontend/                # React (Vite + TS + Tailwind)
│   ├── src/
│   │   ├── api/             # Client Axios
│   │   ├── context/         # AuthContext
│   │   ├── components/      # Layout, Navbar, ProtectedRoute
│   │   └── pages/           # Home, Services, Quote, Dashboards, etc.
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Démarrage rapide

### Backend

1. Créer un environnement virtuel et installer les dépendances :

   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   ```

2. Copier `.env.example` en `.env`. Pour démarrer sans PostgreSQL, mettre `USE_SQLITE=True` dans `.env` (base SQLite en local). Sinon renseigner `DB_*` pour PostgreSQL.

3. Créer la base PostgreSQL puis lancer les migrations :

   ```bash
   python manage.py makemigrations users services quotes orders payments reviews
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py create_default_admin   # crée admin@admin.com / admin
   python manage.py runserver
   ```

L’API est disponible sur `http://localhost:8000/api/`.

### Frontend

1. Installer et lancer le frontend (proxy API vers le backend) :

   ```bash
   cd frontend
   npm install
   npm run dev
   ```

2. Ouvrir `http://localhost:3000`.

## Rôles utilisateurs

- **Admin** : accès admin Django + dashboard, gestion services, devis, commandes, stats.
- **Staff / Employé** : peut être affecté aux commandes.
- **Client** : inscription, demande de devis, suivi des commandes, avis.

## Exemples de requêtes API

Voir le fichier [API_EXAMPLES.md](API_EXAMPLES.md) pour les endpoints et exemples (auth, services, devis, commandes, dashboard).

## Sécurité

- Authentification JWT (access + refresh).
- Permissions par rôle (IsAdmin, IsStaff, IsOwnerOrStaff).
- CORS configuré pour le frontend.
- Validation des données côté backend.

## Bonus prévus (à brancher)

- Notifications email (réinitialisation mot de passe, confirmation devis).
- Génération PDF pour devis (reportlab / WeasyPrint).
- Export Excel (openpyxl).
- Intégration Stripe pour paiement en ligne.
- Système de promo / réduction (champs déjà présents sur les devis).
