Best Deals – Price Comparison Web App
  Best Deals is a Django-based web application that helps users compare product prices between Amazon and Flipkart and find the best available deal.
  This project was developed as a **mini project** to demonstrate full-stack web development using Python and Django.
  
Features
	- User Registration and Login
	- Admin Dashboard to manage products
	- Product Search System
	- Amazon vs Flipkart Price Comparison
	- Best Deal Detection
	- Savings Calculation
	- Product Image Display
	- Logout System
	- Error Handling for Invalid Login
	- "No Item Found" message for incorrect search

Tech Stack
	Backend
		- Python
		- Django
	Frontend
		- HTML
		- CSS

Database
	- SQLite

Other Tools
	- Git
	- GitHub
	- VS Code

Project Structure
	bestdeals
	│
	├── backend
	│ ├── backend (project settings)
	│ ├── users (user authentication)
	│ ├── products (product management)
	│ ├── static
	│ │ ├── css
	│ │ └── images
	│ ├── media
	│ ├── db.sqlite3
	│ └── manage.py	

Installation
	Clone the repository:
	  git clone https://github.com/yourusername/best-deals-price-comparison.git
	Navigate to project:
  	cd best-deals-price-comparison/backend
	Create virtual environment:
	  python -m venv venv
	Activate environment:
  	venv\Scripts\activate
	Install dependencies:
  	pip install -r requirements.txt
	Run migrations:
  	python manage.py migrate
  Run server:
	  python manage.py runserver
	Open browser:
	  http://127.0.0.1:8000/

Admin Panel
	Admin can manage products from:
	http://127.0.0.1:8000/admin/
  
License
	This project is for educational purposes.
