# CarPool - Carpooling Web Application

A Django-based web application that enables users to share rides, book trips, and manage their carpooling activities. The platform connects drivers and passengers, facilitating cost-effective and eco-friendly transportation.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Project](#running-the-project)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)
- [Usage Examples](#usage-examples)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **User Authentication**: Secure signup and login system with session management
- **Trip Management**: 
  - Create new trips with route details, timing, and pricing
  - View available trips on the homepage
  - Book trips as a passenger
  - Cancel booked trips
- **User Profile**: 
  - View and update personal information
  - Track trip history and statistics
  - View average ratings received
- **Rating System**: Rate drivers after completing trips
- **Real-time Availability**: Track available spots for each trip
- **Session Management**: Secure session-based authentication

## 🛠 Tech Stack

### Backend
- **Framework**: Django 4.1.7
- **Language**: Python 3.x
- **Database**: MySQL (MariaDB)
- **Database Connector**: mysql-connector-python

### Frontend
- **HTML5**: Template-based rendering
- **CSS3**: Custom styling with Bootstrap 4
- **JavaScript**: jQuery for AJAX requests and DOM manipulation
- **Bootstrap**: Responsive UI framework

## 📁 Project Structure

```
CarPool/
├── carpooling/              # Django project settings
│   ├── __init__.py
│   ├── settings.py          # Project configuration
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── carpoolingapp/           # Main application
│   ├── __init__.py
│   ├── models.py            # Database models (currently empty)
│   ├── views.py             # View functions and API endpoints
│   ├── urls.py              # App URL patterns
│   ├── admin.py             # Django admin configuration
│   └── migrations/          # Database migrations
├── templates/               # HTML templates
│   ├── login/
│   │   ├── login.html
│   │   └── signup.html
│   └── home/
│       ├── home.html
│       ├── addTrip.html
│       ├── viewTrip.html
│       ├── myProfile.html
│       └── updateProfile.html
├── static/                  # Static files
│   ├── bootstrap.css
│   ├── bootstrap.js
│   ├── jquery.js
│   ├── index.css
│   └── images/
├── car_pooling_app.sql      # Database schema dump
├── manage.py                # Django management script
└── README.md
```

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python** 3.8 or higher
- **MySQL** 5.7+ or MariaDB 10.4+
- **pip** (Python package manager)
- **Git** (for version control)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd CarPool
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

1. Create a MySQL database:
```sql
CREATE DATABASE car_pooling_app;
```

2. Import the database schema:
```bash
mysql -u root -p car_pooling_app < car_pooling_app.sql
```

Or manually execute the SQL file in your MySQL client.

## ⚙️ Configuration

### Database Configuration

Update `carpooling/settings.py` with your database credentials:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "car_pooling_app",
        "USER": "your_username",
        "PASSWORD": "your_password",
        "HOST": "127.0.0.1",
        "PORT": "3306",
    }
}
```

### Security Settings

**⚠️ Important**: Before deploying to production:

1. Change the `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Update `ALLOWED_HOSTS` with your domain
4. Use environment variables for sensitive data

### Static Files

Static files are configured to be served from the `static/` directory. In production, configure a web server (nginx, Apache) to serve static files.

## 🏃 Running the Project

### Development Server

1. Activate your virtual environment
2. Run migrations (if needed):
```bash
python manage.py migrate
```

3. Start the development server:
```bash
python manage.py runserver
```

4. Open your browser and navigate to:
```
http://127.0.0.1:8000/carpooling/view/login
```

### Admin Panel

Access the Django admin panel at:
```
http://127.0.0.1:8000/admin/
```

Create a superuser to access the admin:
```bash
python manage.py createsuperuser
```

## 🔌 API Endpoints

### Authentication
- `POST /carpooling/api/signup` - User registration
- `POST /carpooling/api/login` - User login
- `GET /carpooling/api/logout` - User logout

### User Management
- `GET /carpooling/api/userDetails` - Get user details
- `PUT /carpooling/api/userDetails` - Update user details
- `GET /carpooling/api/myProfile` - Get user profile with statistics

### Trip Management
- `GET /carpooling/api/home` - Get all available trips
- `POST /carpooling/api/addTrip` - Create a new trip
- `POST /carpooling/api/bookTrip` - Book a trip
- `GET /carpooling/api/viewTrips` - View user's booked trips
- `POST /carpooling/api/cancelTrip` - Cancel a booked trip

### Ratings
- `POST /carpooling/api/rateTrip` - Add rating for a trip
- `GET /carpooling/api/viewRatings` - View ratings received

### View Routes (HTML Pages)
- `GET /carpooling/view/login` - Login page
- `GET /carpooling/view/signup` - Signup page
- `GET /carpooling/view/home` - Homepage
- `GET /carpooling/view/addTrip` - Add trip page
- `GET /carpooling/view/viewTrips` - View trips page
- `GET /carpooling/view/myProfile` - Profile page
- `GET /carpooling/view/updateProfile` - Update profile page

## 🗄️ Database Schema

### Tables

1. **user**: Stores user account information
   - `user_id` (Primary Key)
   - `user_name`
   - `user_pwd`
   - `user_email`
   - `user_mobile_no`

2. **trip_details**: Stores trip information
   - `trip_details_id` (Primary Key)
   - `trip_from`
   - `trip_to`
   - `trip_date`
   - `trip_driver_id` (Foreign Key → user)
   - `trip_car_number`
   - `trip_total_spots`
   - `trip_charges_per_person`
   - `trip_spots_available`
   - `trip_time`
   - `trip_route_details`

3. **trips**: Stores trip bookings
   - `trip_id` (Primary Key)
   - `passenger_u_id` (Foreign Key → user)
   - `trip_charges_paid`
   - `trip_status`
   - `trip_details_id` (Foreign Key → trip_details)

4. **ratings**: Stores user ratings
   - `r_id` (Primary Key)
   - `r_given_by` (Foreign Key → user)
   - `r_given_to` (Foreign Key → user)
   - `r_for_trip` (Foreign Key → trip_details)
   - `r_ratings`

## 💡 Usage Examples

### Signup Request
```javascript
$.ajax({
    type: "POST",
    url: "http://127.0.0.1:8000/carpooling/api/signup",
    data: JSON.stringify({
        user_name: "John Doe",
        user_pwd: "password123",
        user_email: "john@example.com",
        user_mobile_no: "1234567890"
    }),
    contentType: "application/json",
    success: function(response) {
        console.log("Signup successful");
    }
});
```

### Login Request
```javascript
$.ajax({
    type: "POST",
    url: "http://127.0.0.1:8000/carpooling/api/login",
    data: JSON.stringify({
        email: "john@example.com",
        password: "password123"
    }),
    contentType: "application/json",
    success: function(response) {
        console.log("Login successful");
    }
});
```

### Add Trip Request
```javascript
$.ajax({
    type: "POST",
    url: "http://127.0.0.1:8000/carpooling/api/addTrip",
    data: JSON.stringify({
        trip_from: "Location A",
        trip_to: "Location B",
        trip_date: "2024-01-15",
        trip_car_number: "ABC123",
        trip_total_spots: 4,
        trip_charges_per_person: 100,
        trip_spots_available: 3,
        trip_time: "2024-01-15 18:00:00",
        trip_route_details: "Via Highway"
    }),
    contentType: "application/json",
    success: function(response) {
        console.log("Trip added successfully");
    }
});
```

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute to this project.

## 📝 License

This project is currently unlicensed. Please contact the project maintainers for licensing information.

## 📞 Support

For issues, questions, or contributions, please open an issue on the GitHub repository.

---

**Note**: This project is in active development. Some features may be incomplete or subject to change.

