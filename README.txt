Little Lemon Restaurant API
============================

API Endpoints:
- GET/POST  /api/menu/           -> List/Create menu items
- GET/PUT/DELETE /api/menu/<id>/ -> Retrieve/Update/Delete a menu item
- GET/POST  /api/bookings/       -> List/Create bookings
- GET/PUT/DELETE /api/bookings/<id>/ -> Retrieve/Update/Delete a booking
- POST      /auth/users/         -> Register a new user
- POST      /auth/token/login/   -> Obtain auth token (username, password)
- GET       /auth/users/me/      -> Get current user profile
- GET       /                    -> Index page (HTML)
- /admin/                        -> Django admin interface

Setup:
1. Create a MySQL database named 'littlelemon'
2. pip install -r requirements.txt
3. python manage.py makemigrations
4. python manage.py migrate
5. python manage.py createsuperuser
6. python manage.py runserver

Testing:
- python manage.py test

API Testing with Insomnia:
1. POST /auth/token/login/ with {"username": "user", "password": "pass"}
2. Copy the auth_token from the response
3. Use "Token <auth_token>" in the Authorization header for protected endpoints
