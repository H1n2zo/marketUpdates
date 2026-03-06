# Online Market — FastAPI Backend

## Setup

### Prerequisites
- Python 3.9+
- XAMPP (MySQL running on localhost:3306)

### Installation Steps

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create MySQL database
# Start XAMPP and ensure MySQL is running
# Create database: online_market

# 4. Run the server
uvicorn main:app --reload
```

## API Docs
Open your browser at: http://localhost:8000/docs

## Database Setup
Make sure to create the `online_market` database in phpMyAdmin or MySQL CLI:
```sql
CREATE DATABASE online_market;
```

The tables will be created automatically when you run the application.

---

## Project Structure

```
online_market/
├── main.py                  # App entry point
├── requirements.txt
├── core/
│   ├── database.py          # SQLite DB + session
│   └── security.py          # JWT auth + role guards
├── models/
│   ├── user.py              # User model (market_head, seller, buyer)
│   └── market.py            # Seller, Product models
├── schemas/
│   ├── user.py              # Pydantic schemas for users
│   └── market.py            # Pydantic schemas for sellers/products
└── routers/
    ├── auth.py              # POST /auth/register, /auth/login
    ├── users.py             # GET /users/me, admin user management
    ├── sellers.py           # CRUD for seller shops
    ├── products.py          # CRUD for products
    └── market.py            # GET /market/sectors (layout map)
```

---

## API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /auth/register | Register a new user |
| POST | /auth/login | Login and get JWT token |

### Users
| Method | Endpoint | Access |
|--------|----------|--------|
| GET | /users/me | All logged-in users |
| GET | /users/ | Market Head only |
| PATCH | /users/{id}/deactivate | Market Head only |
| PATCH | /users/{id}/activate | Market Head only |

### Sellers
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /sellers/ | List all sellers (filter by sector/availability) |
| GET | /sellers/{id} | Full seller profile + products + location |
| POST | /sellers/ | Register your shop (Seller/Market Head) |
| PATCH | /sellers/{id} | Update shop / toggle availability |
| DELETE | /sellers/{id} | Market Head only |

### Products
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /products/ | Browse all products (search, filter, availability) |
| GET | /products/{id} | Product detail with price range |
| GET | /products/{id}/sellers | All sellers carrying this product + locations |
| POST | /products/ | Add product to your shop |
| PATCH | /products/{id} | Update product or price range |
| DELETE | /products/{id} | Remove product |

### Market Map
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /market/sectors | Full market layout with zone info + seller counts |
| GET | /market/sectors/{sector}/sellers | Sellers in a specific zone |

---

## Market Sectors
| Key | Label | Zone |
|-----|-------|------|
| fish | Fish & Seafood | Zone A |
| meat | Meat | Zone B |
| fruits_and_vegetables | Fruits & Vegetables | Zone C |
| tools_and_materials | Tools & Materials | Zone D |
| other | General / Other | Zone E |

---

## User Roles
| Role | Permissions |
|------|-------------|
| buyer | Browse products, sellers, market map |
| seller | + Manage own shop and product listings |
| market_head | + Manage all sellers and user accounts |
