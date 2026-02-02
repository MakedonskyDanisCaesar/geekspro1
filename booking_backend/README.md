# Booking Backend (Django REST Framework)

This project implements:
- CustomUser with roles: user / staff / admin
- Services (owned by staff/admin)
- TimeSlots for services
- Bookings for free slots
- JWT authentication using `djangorestframework-simplejwt` (with token blacklist)

Quickstart:
1. Create virtualenv, install requirements: `pip install -r requirements.txt`
2. Run migrations:
   - `python manage.py makemigrations`
   - `python manage.py migrate`
3. Create superuser: `python manage.py createsuperuser`
4. Run server: `python manage.py runserver`

API endpoints (examples):
- POST /api/auth/register/ -> register
- POST /api/auth/login/ -> obtain access & refresh (custom payload includes id,email,role)
- POST /api/auth/token/refresh/ -> refresh
- POST /api/auth/logout/ -> blacklist refresh token (body: {"refresh": "<token>"})
- GET /api/services/ -> list services (public)
- POST /api/services/ -> create service (staff/admin)
- GET /api/slots/?service=<id> -> list slots for service (public)
- POST /api/bookings/ -> create booking (authenticated) body: {"slot_id": <id>}
- DELETE /api/bookings/<id>/ -> cancel booking (owner or service owner or admin)

Notes:
- This is a minimal, production-ready starting point; add validations, throttling, tests, and refine permission logic as needed.
