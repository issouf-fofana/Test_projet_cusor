# Exemples de requêtes API

Base URL : `http://localhost:8000/api/` (ou via proxy frontend `/api/`).

## Authentification (JWT)

### Inscription

```http
POST /api/auth/register/
Content-Type: application/json

{
  "email": "client@example.com",
  "password": "MotDePasse123!",
  "password_confirm": "MotDePasse123!",
  "first_name": "Jean",
  "last_name": "Dupont",
  "phone": "0612345678"
}
```

### Connexion

```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "client@example.com",
  "password": "MotDePasse123!"
}

Réponse : { "access": "<access_token>", "refresh": "<refresh_token>", "user": { ... } }
```

### Rafraîchir le token

```http
POST /api/auth/refresh/
Content-Type: application/json

{ "refresh": "<refresh_token>" }

Réponse : { "access": "<nouveau_access_token>" }
```

### Profil (authentifié)

```http
GET /api/auth/profile/
Authorization: Bearer <access_token>
```

### Changer le mot de passe (authentifié)

```http
POST /api/auth/change-password/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "old_password": "ancien",
  "new_password": "Nouveau123!",
  "new_password_confirm": "Nouveau123!"
}
```

---

## Services (public / admin)

### Liste des catégories (public)

```http
GET /api/categories/
```

### Liste des services (public, filtrage et recherche)

```http
GET /api/services/
GET /api/services/?category__slug=menage
GET /api/services/?search=repassage
```

### Détail d’un service (public)

```http
GET /api/services/<slug>/
```

### Créer / modifier un service (admin)

```http
POST /api/admin/services/
Authorization: Bearer <access_token>
Content-Type: application/json (ou multipart si image)

{
  "name": "Ménage complet",
  "slug": "menage-complet",
  "description": "...",
  "category": 1,
  "base_price": "45.00",
  "estimated_duration_minutes": 120,
  "is_active": true
}

PATCH /api/admin/services/<id>/
```

---

## Devis

### Créer une demande de devis (client authentifié)

```http
POST /api/quotes/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "preferred_date": "2025-03-15",
  "duration_hours": "2.5",
  "address": "12 rue Example",
  "city": "Paris",
  "postal_code": "75001",
  "comments": "Préférer le matin.",
  "items": [
    { "service": 1, "quantity": 1 },
    { "service": 2, "quantity": 2 }
  ]
}
```

### Liste des devis (client = les siens, admin = tous)

```http
GET /api/quotes/list/
Authorization: Bearer <access_token>
```

### Détail d’un devis

```http
GET /api/quotes/<id>/
Authorization: Bearer <access_token>
```

### Admin : modifier un devis (statut, montant, remise, notes)

```http
PATCH /api/quotes/<id>/admin/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "status": "ACCEPTED",
  "total_amount": "120.00",
  "discount_amount": "10.00",
  "admin_notes": "Client fidèle"
}
```

---

## Commandes

### Créer une commande à partir d’un devis accepté (admin)

```http
POST /api/orders/create-from-quote/
Authorization: Bearer <access_token>
Content-Type: application/json

{ "quote_id": 1 }
```

### Liste des commandes (client = les siennes, admin = toutes)

```http
GET /api/orders/
Authorization: Bearer <access_token>
```

### Détail d’une commande

```http
GET /api/orders/<id>/
Authorization: Bearer <access_token>
```

### Admin : affecter un employé, statut, date

```http
PATCH /api/orders/<id>/admin/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "assigned_to": 2,
  "status": "IN_PROGRESS",
  "scheduled_date": "2025-03-15",
  "notes": "..."
}
```

---

## Paiements

### Liste des paiements (optionnel : ?order_id=1)

```http
GET /api/payments/
GET /api/payments/?order_id=1
Authorization: Bearer <access_token>
```

### Créer un paiement

```http
POST /api/payments/create/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "order": 1,
  "amount": "110.00",
  "method": "ONSITE"
}
```

---

## Avis

### Créer un avis (client, commande terminée)

```http
POST /api/reviews/create/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "order": 1,
  "rating": 5,
  "comment": "Très satisfait."
}
```

### Liste des avis (filtres : service_id, order_id)

```http
GET /api/reviews/?service_id=1
GET /api/reviews/?order_id=1
```

### Moyenne des notes d’un service

```http
GET /api/reviews/rating/?service_id=1
```

---

## Dashboard (admin)

### Statistiques globales

```http
GET /api/dashboard/stats/
Authorization: Bearer <access_token>

Réponse : {
  "total_clients": 42,
  "total_orders": 120,
  "orders_this_month": 15,
  "monthly_revenue": 2500.00,
  "pending_quotes": 5
}
```

### Services les plus demandés

```http
GET /api/dashboard/top-services/
Authorization: Bearer <access_token>
```

### Données pour graphique (revenus par mois)

```http
GET /api/dashboard/chart-data/
Authorization: Bearer <access_token>
```
