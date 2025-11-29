# Installation Guide

This guide provides detailed step-by-step instructions for installing and setting up the CarPool application.

## Prerequisites

Before installing CarPool, ensure you have the following software installed:

### Required Software

1. **Python 3.8 or higher**
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify installation: `python --version` or `python3 --version`

2. **MySQL 5.7+ or MariaDB 10.4+**
   - Download MySQL from [mysql.com](https://dev.mysql.com/downloads/)
   - Or MariaDB from [mariadb.org](https://mariadb.org/download/)
   - Verify installation: `mysql --version`

3. **pip** (Python package manager)
   - Usually comes with Python
   - Verify: `pip --version` or `pip3 --version`

4. **Git** (optional, for cloning)
   - Download from [git-scm.com](https://git-scm.com/downloads)

## Step-by-Step Installation

### Step 1: Clone or Download the Repository

**Option A: Using Git**
```bash
git clone <repository-url>
cd CarPool
```

**Option B: Download ZIP**
- Download the project ZIP file
- Extract to your desired location
- Navigate to the extracted folder

### Step 2: Create Virtual Environment

Creating a virtual environment isolates project dependencies:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt when activated.

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install manually:
```bash
pip install django==4.1.7
pip install mysql-connector-python
```

### Step 4: Set Up MySQL Database

1. **Start MySQL Service**
   - Windows: Start MySQL service from Services
   - Linux: `sudo systemctl start mysql`
   - Mac: `brew services start mysql`

2. **Access MySQL**
   ```bash
   mysql -u root -p
   ```

3. **Create Database**
   ```sql
   CREATE DATABASE car_pooling_app;
   EXIT;
   ```

4. **Import Database Schema**
   ```bash
   mysql -u root -p car_pooling_app < car_pooling_app.sql
   ```

   Or manually:
   ```bash
   mysql -u root -p
   USE car_pooling_app;
   SOURCE car_pooling_app.sql;
   ```

### Step 5: Configure Database Settings

Edit `carpooling/settings.py`:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "car_pooling_app",
        "USER": "your_mysql_username",      # Change this
        "PASSWORD": "your_mysql_password",   # Change this
        "HOST": "127.0.0.1",
        "PORT": "3306",
        "OPTIONS": {"init_command": "SET sql_mode='STRICT_TRANS_TABLES'"},
    }
}
```

### Step 6: Run Django Migrations

```bash
python manage.py migrate
```

### Step 7: Create Superuser (Optional)

For accessing Django admin panel:

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin user.

### Step 8: Collect Static Files (Production)

For production, collect static files:

```bash
python manage.py collectstatic
```

### Step 9: Start Development Server

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

## Verification

1. **Check Server**
   - Open browser: `http://127.0.0.1:8000/carpooling/view/login`
   - You should see the login page

2. **Check Database Connection**
   - If you see errors, verify database credentials in `settings.py`
   - Ensure MySQL service is running

3. **Check Admin Panel**
   - Navigate to: `http://127.0.0.1:8000/admin/`
   - Login with superuser credentials

## Troubleshooting

### Common Issues

**Issue: `ModuleNotFoundError: No module named 'django'`**
- Solution: Activate virtual environment and install dependencies

**Issue: `django.db.utils.OperationalError: (2003, "Can't connect to MySQL server")`**
- Solution: 
  - Check MySQL service is running
  - Verify database credentials in `settings.py`
  - Check firewall settings

**Issue: `mysql.connector.errors.ProgrammingError: Access denied`**
- Solution: Verify MySQL username and password

**Issue: `django.core.exceptions.ImproperlyConfigured: Error loading MySQLdb module`**
- Solution: Install mysql-connector-python: `pip install mysql-connector-python`

**Issue: Static files not loading**
- Solution: 
  - Check `STATICFILES_DIRS` in `settings.py`
  - Ensure static files exist in `static/` directory
  - Run `python manage.py collectstatic` (for production)

### Database Connection Issues

If you encounter database connection errors:

1. Verify MySQL is running:
   ```bash
   # Windows
   net start mysql
   
   # Linux
   sudo systemctl status mysql
   ```

2. Test MySQL connection:
   ```bash
   mysql -u root -p
   ```

3. Check database exists:
   ```sql
   SHOW DATABASES;
   ```

4. Verify user permissions:
   ```sql
   GRANT ALL PRIVILEGES ON car_pooling_app.* TO 'your_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

## Production Deployment

For production deployment:

1. Set `DEBUG = False` in `settings.py`
2. Update `ALLOWED_HOSTS` with your domain
3. Change `SECRET_KEY` to a secure random value
4. Use environment variables for sensitive data
5. Configure a web server (nginx/Apache) for static files
6. Use a production database (not SQLite)
7. Set up SSL/HTTPS
8. Configure proper logging

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [MySQL Documentation](https://dev.mysql.com/doc/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

## Need Help?

If you encounter issues not covered here:
1. Check the [README.md](README.md) for general information
2. Review [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines
3. Open an issue on GitHub with error details

