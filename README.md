# Django E-Commerce Website

A full-stack e-commerce web application developed using Python and Django. The application allows users to browse products, manage shopping carts, place orders, apply discount coupons, write product reviews, and manage wishlists.

This project demonstrates practical implementation of Django, Django ORM, user authentication, database relationships, and responsive frontend development.

## Features

- User registration, login, and logout
- Product listing with search and category filtering
- Product details with images
- Shopping cart with quantity management
- Checkout with delivery details validation
- Order placement and order history
- Automatic stock management after successful orders
- Coupon codes and discount calculation
- Product reviews and ratings
- Wishlist management
- User profile management
- Django Admin dashboard for managing products and orders
- Responsive frontend design for desktop and mobile devices

## Technologies Used

### Backend
- Python
- Django
- Django ORM

### Frontend
- HTML5
- CSS3
- Bootstrap 5

### Database
- SQLite

### Tools
- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
EcommerceWebsite/
│
├── cart/
├── products/
├── ecommerce/
├── templates/
├── media/
├── screenshots/
├── manage.py
├── .gitignore
└── README.md
```

**Note:** The `.env` file contains sensitive configuration and is excluded from GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/PurnaChandra01/Django-Ecommerce-Website.git
```

### 2. Navigate to the project folder

```bash
cd Django-Ecommerce-Website
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install required packages

```bash
pip install django pillow python-dotenv
```

### 6. Configure environment variables

Create a `.env` file in the project root directory and add:

```text
DJANGO_SECRET_KEY=your-secret-key
```

Generate your own Django secret key. Never upload your actual `.env` file to GitHub.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Screenshots

### 1. Home Page

![Home Page](screenshots/home.png)

### 2. Product Details Page

![Product Details](screenshots/product_details.png)

### 3. Shopping Cart

![Shopping Cart](screenshots/cart.png)

### 4. Checkout Page

![Checkout](screenshots/checkout.png)

### 5. Order History

![Order History](screenshots/orders.png)

### 6. Wishlist

![Wishlist](screenshots/wishlist.png)

## License

This project is created for educational and portfolio purposes.