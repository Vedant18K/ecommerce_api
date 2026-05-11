# 🛒 Ecommerce API

A beginner-friendly Ecommerce Backend API built using FastAPI and SQLAlchemy.

This project includes:

- JWT Authentication
- Role-Based Access Control (RBAC)
- Seller/Admin Product Management
- Cart System
- SQLite Database Integration

---

# 🚀 Tech Stack

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- JWT Authentication
- Passlib + bcrypt

---

# 📂 Project Structure

ecommerce_api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   │
│   └── routes/
│       ├── auth_routes.py
│       ├── seller_routes.py
│       ├── product_routes.py
│       └── cart_routes.py
│
├── tests/
├── requirements.txt
├── .gitignore
└── README.md

---

# 🔐 Features

## Authentication
- User Signup
- User Login
- Password Hashing
- JWT Token Authentication

---

## Role-Based Access Control

### Customer
- View Products
- Add to Cart
- Remove Cart Items

### Seller
- Create Products

### Admin
- Create Products
- Manage Seller Permissions

---

# 🛍️ Product Features

- Create Product
- View All Products
- View Single Product

---

# 🛒 Cart Features

- Add to Cart
- View Cart
- Remove Cart Item

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL