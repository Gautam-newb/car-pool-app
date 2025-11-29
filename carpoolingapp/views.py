"""
Django views for the CarPool carpooling application.

This module contains all view functions and API endpoints for user authentication,
trip management, booking, and profile operations.

Note: This module uses raw SQL queries. For production, consider migrating to
Django ORM for better security and maintainability.
"""

from django.shortcuts import render, redirect, reverse
from django.http import HttpResponse, JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
import mysql.connector as mcdb

# Database connection setup
# TODO: Move database credentials to environment variables for security
conn = mcdb.connect(host="localhost", user="root", passwd="augustus555", database='car_pooling_app')
print('Successfully connected to database')
cur = conn.cursor()

# Global state for tracking logged-in user (legacy, now using sessions)
states = {
    'logged_in_user': 0
}


def hello(request):
    """
    Simple test view function.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Simple "Hello World" message
    """
    return HttpResponse("<h1>Hello World</h1>")


@csrf_exempt
def signupReq(request):
    """
    API endpoint for user registration.
    
    Accepts POST request with JSON body containing:
    - user_name: User's full name
    - user_pwd: User's password (should be hashed in production)
    - user_email: User's email address
    - user_mobile_no: User's mobile number
    
    Args:
        request: HTTP request object with JSON body
        
    Returns:
        HttpResponse: Success message
        
    Security Note: This endpoint is vulnerable to SQL injection.
    Consider using parameterized queries or Django ORM.
    """
    body_unicode = request.body.decode('utf-8')
    body = json.loads(body_unicode)
    print("==========================")
    print("received req: ", body)
    print("==========================")
    if request.method == "POST":
        # TODO: Use parameterized queries to prevent SQL injection
        cur.execute("INSERT INTO `user` (`user_name`, `user_pwd`, `user_email`,`user_mobile_no`) VALUES ('{}', '{}', '{}', '{}')".format(
            body['user_name'],
            body['user_pwd'],
            body['user_email'],
            body['user_mobile_no']
        ))
        conn.commit()
    return HttpResponse("<h1>Request Successful</h1>")

@csrf_exempt 
def loginReq(request):
    """
    API endpoint for user authentication.
    
    Validates user credentials (email and password) and creates a session
    if authentication is successful.
    
    Accepts POST request with JSON body containing:
    - email: User's email address
    - password: User's password
    
    Args:
        request: HTTP request object with JSON body
        
    Returns:
        HttpResponse: Success message if login successful
        
    Security Notes:
    - Passwords should be hashed and compared securely
    - Consider using Django's built-in authentication system
    - SQL injection vulnerability exists - use parameterized queries
    """
    body_unicode = request.body.decode('utf-8')
    body = json.loads(body_unicode)
    print("==========================")
    print("received req: ", body)
    print("==========================")
    content = body['email']
    if request.method == 'POST':
        print("REQUEEESSSTTT METHODDDD IS POSTTTTT")
        print("request post: ", request.POST)
        admin_email = body['email']
        admin_pass = body['password']
        
        # TODO: Use parameterized queries to prevent SQL injection
        cur.execute("SELECT `user_id`, `user_email`, `user_pwd` FROM `user` WHERE `user_email` = '{}' AND `user_pwd` = '{}' ".format(admin_email,admin_pass))
        data = cur.fetchone()
        if data is not None:
            print(data)
            loggedInUser = data[0]
            print("loggedInUser: ", loggedInUser)
            states['logged_in_user'] = data[0]
            if len(data) > 0:
                # Store user ID in session for authentication
                loggedInUser_id = data[0]
                request.session['user_id'] = loggedInUser_id
                return HttpResponse("<h1>Login Successful</h1>")

@csrf_exempt
def loginView(request):
    """
    View function to render the login page.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered login.html template
    """
    print("inside the login view")
    return render(request,'login/login.html')


@csrf_exempt
def signupView(request):
    """
    View function to render the signup/registration page.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered signup.html template
    """
    return render(request,'login/signup.html')

@csrf_exempt
def userDetails(request):
    """
    API endpoint for retrieving and updating user details.
    
    GET: Retrieves current user's details from session
    PUT: Updates user information (name, password, email, mobile)
    
    Args:
        request: HTTP request object
            - GET: No body required, uses session user_id
            - PUT: JSON body with fields to update (user_name, user_pwd, 
                   user_email, user_mobile_no)
        
    Returns:
        GET: JsonResponse with user details
        PUT: HttpResponse with success message
        
    Security Note: SQL injection vulnerability - use parameterized queries
    """
    if request.method == "GET":
        # Retrieve user details from database using session user_id
        cur.execute("SELECT * FROM `user` WHERE user_id ='{}'".format(request.session['user_id']))
        data = cur.fetchall()
        dataArr = []
        print("-------------------------")
        print(data)
        print("-------------------------")        
        temp = {
            'user_name': data[0][1],
            'user_pwd': data[0][2],
            'user_email': data[0][3],
            'user_mob': data[0][4],
            'u_id': data[0][0]
        }
        return JsonResponse(temp)
    
    if request.method == "PUT":
        body_unicode = request.body.decode('utf-8')
        body = json.loads(body_unicode)
        print("==========================")
        print("received req: ", body)
        print("==========================")
        print("request.session['user_id']: ", request.session['user_id'])
        
        # Update individual fields if present in request body
        if "user_name" in body:
            cur.execute("UPDATE `user` SET user_name = '{}' WHERE user_id = '{}'".format(body['user_name'],request.session['user_id']))
            conn.commit()
        if "user_pwd" in body:
            cur.execute("UPDATE `user` SET user_pwd = '{}' WHERE user_id = '{}'".format(body['user_pwd'],request.session['user_id']))
            conn.commit()
        if "user_email" in body:
            cur.execute("UPDATE `user` SET user_email = '{}' WHERE user_id = '{}'".format(body['user_email'],request.session['user_id']))
            conn.commit()
        if "user_mobile_no" in body:
            cur.execute("UPDATE `user` SET user_mobile_no = '{}' WHERE user_id = '{}'".format(body['user_mobile_no'],request.session['user_id']))
            conn.commit()
    return HttpResponse("<h1>Details Updated Successfully</h1>")

@csrf_exempt
def updateUserView(request):
    """
    View function to render the update profile page.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered updateProfile.html template
    """
    return render(request,"home/updateProfile.html")


@csrf_exempt
def home(request):
    """
    API endpoint to retrieve all available trips.
    
    Fetches all trip details from the database and returns them as JSON.
    Originally designed to filter by current date, but currently returns all trips.
    
    Args:
        request: HTTP request object
        
    Returns:
        JsonResponse: Dictionary containing 'data' key with list of trip objects
        Each trip object contains:
        - trip_details_id, trip_from, trip_to, trip_date, trip_driver_id,
          trip_car_number, trip_total_spots, trip_charges_per_person,
          trip_spots_available, trip_time, trip_route_details
    """
    print("Home page request called")
    import datetime   
    dt = datetime.datetime.now()

    # Query to load all available trips
    # Note: Originally filtered by date, but currently shows all trips
    # cur.execute("SELECT * FROM `trip_details` WHERE trip_date = '{}'".format(str(dt).split(" ")[0]))
    cur.execute("SELECT * FROM `trip_details`")
    data = cur.fetchall()
    print("==========================")
    print("received response data: ", data)
    print("==========================")
    
    # Transform database rows into dictionary format
    dataArr = []
    for i in data:
        temp = {
            'trip_details_id': i[0],
            'trip_from':i[1],
            'trip_to': i[2],
            'trip_date': i[3],
            'trip_driver_id': i[4],
            'trip_car_number': i[5],
            'trip_total_spots': i[6],
            'trip_charges_per_person': i[7],
            'trip_spots_available': i[8],
            'trip_time': i[9],
            'trip_route_details': i[10]
        }
        dataArr.append(temp)
    returnDic = {
        'data': dataArr
    }
    return JsonResponse(returnDic)

@csrf_exempt
def homeView(request):
    """
    View function to render the homepage.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered home.html template
    """
    print("Homepage view called")
    return render(request, 'home/home.html')
    

@csrf_exempt
def addTrip(request):
    """
    API endpoint to create a new trip.
    
    Allows authenticated users (drivers) to create a new carpooling trip.
    The trip_driver_id is automatically set from the session.
    
    Accepts POST request with JSON body containing:
    - trip_from: Starting location
    - trip_to: Destination
    - trip_date: Date of the trip (YYYY-MM-DD)
    - trip_car_number: Vehicle registration number
    - trip_total_spots: Total available seats
    - trip_charges_per_person: Cost per passenger
    - trip_spots_available: Available seats (usually same as total_spots initially)
    - trip_time: Departure time (datetime format)
    - trip_route_details: Route description/details
    
    Args:
        request: HTTP request object with JSON body and session
        
    Returns:
        HttpResponse: Success message
        
    Security Note: SQL injection vulnerability - use parameterized queries
    """
    if request.method == 'POST':
        body_unicode = request.body.decode('utf-8')
        reqBody = json.loads(body_unicode)
        print("==========================")
        print("received req: ", reqBody)
        print("==========================")
        
        # Insert new trip with driver ID from session
        cur.execute("INSERT INTO `trip_details` (`trip_from`, `trip_to`, `trip_date`, `trip_driver_id`, `trip_car_number`, `trip_total_spots`, `trip_charges_per_person`, `trip_spots_available`, `trip_time`, `trip_route_details`) VALUES ('{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}')".format(
            reqBody['trip_from'],
            reqBody['trip_to'],
            reqBody['trip_date'],
            request.session['user_id'],
            reqBody['trip_car_number'],
            reqBody['trip_total_spots'],
            reqBody['trip_charges_per_person'],
            reqBody['trip_spots_available'],
            reqBody['trip_time'],
            reqBody['trip_route_details']

        ))
        conn.commit()
        return HttpResponse("<h1>Trip Details Added Successfully</h1>")

@csrf_exempt
def addTripView(request):
    """
    View function to render the add trip page.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered addTrip.html template
    """
    print("add trip view called")
    return render(request, 'home/addTrip.html')


@csrf_exempt
def bookTrip(request):
    """
    API endpoint to book a trip as a passenger.
    
    Creates a booking record and decrements available spots for the trip.
    The passenger ID is taken from the session.
    
    Accepts POST request with JSON body containing:
    - trip_charges_paid: Amount paid for the trip
    - trip_status: Status of booking (usually "Booked")
    - trip_details_id: ID of the trip to book
    
    Args:
        request: HTTP request object with JSON body and session
        
    Returns:
        HttpResponse: Success message
        
    Note: The booking process is not atomic - consider using transactions
    Security Note: SQL injection vulnerability - use parameterized queries
    """
    print("INSIDE BO")
    print("request session: ", request.session)
    print("request session user_id: ", )
    if request.method == 'POST':
        body_unicode = request.body.decode('utf-8')
        reqBody = json.loads(body_unicode)
        print("==========================")
        print("received req: ", reqBody)
        print("==========================")
        
        # Create booking record
        cur.execute("INSERT INTO `trips` (`passenger_u_id`, `trip_charges_paid`, `trip_status`,`trip_details_id`) VALUES ('{}', '{}', '{}', '{}')".format(
            request.session['user_id'],
            reqBody['trip_charges_paid'],
            reqBody['trip_status'],
            reqBody['trip_details_id']
        ))
        # Decrement available spots (only if spots > 0)
        cur.execute("UPDATE `trip_details` SET `trip_spots_available` = `trip_spots_available` - 1 WHERE `trip_details_id` = {} AND `trip_spots_available` > 0".format(reqBody['trip_details_id']))
        conn.commit()
        return HttpResponse("<h1>Trip Booked Successfully</h1>")

@csrf_exempt
def viewTrips(request):
    """
    API endpoint to retrieve all trips booked by the current user.
    
    Fetches all trips where the logged-in user is a passenger.
    Returns trip details joined with trip_details table.
    
    Args:
        request: HTTP request object with session
        
    Returns:
        JsonResponse: Dictionary containing:
        - 'data': List of trip objects with booking and trip details
        - 'logged_in_user': Current user's ID from session
        
    Each trip object contains:
    - trip_id, trip_charges_paid, trip_status, trip_details_id,
      trip_from, trip_to, trip_date, trip_car_number,
      trip_route_details, trip_time, trip_driver_id
    """
    if request.method == 'GET':
        print("inside view trips")
        import datetime   
        dt = datetime.datetime.now()
        
        # Query to fetch user's booked trips with trip details
        # Originally filtered by date, but currently shows all trips
        cur.execute("SELECT trips.trip_id, trips.trip_charges_paid, trips.trip_status, trips.trip_details_id, trip_details.trip_from,trip_details.trip_to, trip_details.trip_date, trip_details.trip_car_number, trip_details.trip_route_details, trip_details.trip_time, trip_details.trip_driver_id FROM `trips` JOIN `trip_details` ON trips.trip_details_id = trip_details.trip_details_id WHERE trips.passenger_u_id = '{}'".format(request.session['user_id']))
        data = cur.fetchall()
        print("data fetched: ", data)
        
        # Transform database rows into dictionary format
        dataArr = []
        for i in data:
            temp = {
                'trip_id': i[0],
                'trip_charges_paid':i[1],
                'trip_status': i[2],
                'trip_details_id': i[3],
                'trip_from': i[4],
                'trip_to': i[5],
                'trip_date': i[6],
                'trip_car_number': i[7],
                'trip_route_details': i[8],
                'trip_time': i[9],
                'trip_driver_id': i[10]
            }
            dataArr.append(temp)
        returnDic = {
            'data': dataArr,
            'logged_in_user': request.session['user_id']
        }
        return JsonResponse(returnDic)

def viewTripView(request):
    """
    View function to render the view trips page.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered viewTrip.html template
    """
    return render(request, 'home/viewTrip.html')


@csrf_exempt
def addRatings(request):
    """
    API endpoint to add a rating for a trip/driver.
    
    Allows users to rate drivers after completing a trip.
    
    Accepts POST request with JSON body containing:
    - r_given_by: User ID of the person giving the rating
    - r_given_to: User ID of the driver being rated
    - r_for_trip: Trip details ID for which the rating is given
    - r_ratings: Rating value (integer, typically 1-5)
    
    Args:
        request: HTTP request object with JSON body
        
    Returns:
        HttpResponse: Success message
        
    Security Note: SQL injection vulnerability - use parameterized queries
    """
    if request.method == 'POST':
        body_unicode = request.body.decode('utf-8')
        reqBody = json.loads(body_unicode)
        print("==========================")
        print("received req: ", reqBody)
        print("==========================")
        cur.execute("INSERT INTO `ratings` (`r_given_by`, `r_given_to`, `r_for_trip`,`r_ratings`) VALUES ('{}', '{}', '{}', '{}')".format(
            reqBody['r_given_by'],
            reqBody['r_given_to'],
            reqBody['r_for_trip'],
            reqBody['r_ratings']
        ))
        conn.commit()
        return HttpResponse("<h1>Trip Ratings Given Successfully</h1>")
    

@csrf_exempt
def viewRatings(request):
    """
    API endpoint to view ratings received by a user.
    
    Currently hardcoded to user ID 1. Should be updated to use session user_id.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Success message (should return rating data)
        
    TODO: Fix hardcoded user ID and return actual rating data as JSON
    Security Note: SQL injection vulnerability - use parameterized queries
    """
    if request.method == 'GET':
        print("inside view ratings")
        # TODO: Replace hardcoded '1' with request.session['user_id']
        cur.execute("SELECT * FROM `ratings` WHERE r_given_to = '{}'".format(1))
        data = cur.fetchall()
        print("data fetched: ", data)
        return HttpResponse("<h1>Trip Ratings Fetch Successfully</h1>")


@csrf_exempt
def cancelTrip(request):
    """
    API endpoint to cancel a booked trip.
    
    Cancels a trip booking by updating the trip status and incrementing
    available spots.
    
    Accepts POST request with JSON body containing:
    - trip_id: ID of the trip booking to cancel
    - trip_details_id: ID of the trip details to update available spots
    
    Args:
        request: HTTP request object with JSON body
        
    Returns:
        HttpResponse: Success message
        
    Note: The cancellation process is not atomic - consider using transactions
    Security Note: SQL injection vulnerability - use parameterized queries
    """
    if request.method == "POST":
        body_unicode = request.body.decode('utf-8')
        reqBody = json.loads(body_unicode)
        print("==========================")
        print("received req: ", reqBody)
        print("==========================")

        # Increment available spots for the trip
        cur.execute("UPDATE `trip_details` SET `trip_spots_available` = `trip_spots_available` + 1 WHERE `trip_details_id` = {} ".format(reqBody['trip_details_id']))
        # Update trip status to 'Cancelled'
        cur.execute("UPDATE `trips` SET `trip_status` = 'Cancelled' WHERE `trip_id` = {} ".format(reqBody['trip_id']))
        conn.commit()
        return HttpResponse("<h1>Trip Canceled</h1>")

@csrf_exempt
def logoutReq(request):
    """
    API endpoint to log out the current user.
    
    Clears the user session and redirects to the login page.
    
    Args:
        request: HTTP request object with session
        
    Returns:
        HttpResponseRedirect: Redirects to login page
    """
    print()
    user_id = request.session['user_id']
    print("request.session: ", request.session)
    print("request session user_id: ", request.session['user_id'])
    # Clear user session
    del request.session['user_id']
    request.session.modified = True
    return redirect("/carpooling/view/login")


@csrf_exempt
def myProfileView(request):
    """
    View function to render the user profile page.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered myProfile.html template
    """
    return render(request, "home/myProfile.html")


@csrf_exempt
def myProfile(request):
    """
    API endpoint to retrieve comprehensive user profile information.
    
    Fetches user details, trip statistics, recent trips, and average ratings.
    
    Args:
        request: HTTP request object with session
        
    Returns:
        JsonResponse: Dictionary containing:
        - 'uData': User information (id, name, email, mobile)
        - 'trip_details_count': Total number of trips created by user
        - 'last_five_trips': Last 5 trips created by user (as driver)
        - 'avg_ratings': Average rating received by user
    """
    uid = request.session['user_id']
    if request.method == "GET":
        # Fetch user basic information
        cur.execute("SELECT user_id, user_name, user_email, user_mobile_no FROM `user` WHERE user_id = '{}'".format(uid))
        uData = cur.fetchone()
        returnDict = {
            'uData': uData
        } 

        # Count total trips created by user (as driver)
        cur.execute("SELECT COUNT(*) FROM `trip_details` WHERE trip_driver_id = '{}'".format(uid))
        trip_details_count = cur.fetchall()
        returnDict['trip_details_count'] = trip_details_count

        # Fetch last 5 trips created by user
        cur.execute("SELECT * FROM `trip_details` WHERE trip_driver_id = '{}' ORDER BY trip_date DESC LIMIT 5".format(uid))
        trip_details = cur.fetchall()
        returnDict['last_five_trips'] = trip_details

        print("return dict: ", returnDict)

        # Calculate average rating received by user
        cur.execute("SELECT AVG(r_ratings) FROM `ratings` WHERE r_given_to = {}".format(int(uid)))
        avg_ratings = cur.fetchall()
        returnDict['avg_ratings'] = avg_ratings

        print("return dict: ", returnDict)
        return JsonResponse(returnDict)