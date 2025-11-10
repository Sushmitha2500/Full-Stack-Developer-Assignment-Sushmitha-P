# E-Commerce Backend (Django) - Submission Package

## Quick start (local)

1. Create virtualenv and activate:
   ```powershell
   cd backend
   python -m venv .venv
   # PowerShell: allow scripts for this session
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations and seed data:
   ```bash
   python manage.py migrate
   python manage.py seed
   ```

4. Start server:
   ```bash
   python manage.py runserver
   ```

API endpoints (examples):
- POST /api/auth/register/  {username, email, password}
- POST /api/auth/token/     {username, password}
- GET  /api/products/
- POST /api/products/       (create)
- GET  /api/orders/
- POST /api/orders/

Admin user (seed): admin / Admin@12345
