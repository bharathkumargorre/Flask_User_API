# Flask User Management API
A simple REST API built using Flask that performs CRUD (Create, Read, Update, Delete) operations on user data.

## Features
* Get all users (GET)
* Add a new user (POST)
* Update an existing user (PUT)
* Delete a user (DELETE)

## Technologies Used
* Python 3
* Flask
* JSON

## Project Structure
Flask_User_API/
│
├── app.py
├── README.md
└── screenshots/

## Installation
1. Clone the repository:
git clone https://github.com/bharathkumargorre/Flask_User_API.git

2. Navigate to the project folder:
cd Flask_User_API

3. Install Flask:
pip install flask

4. Run the application:
python app.py

## API Endpoints

### GET All Users
GET /users

### Add User
POST /users
Sample JSON:

{
"name": "Bharath",
"email": "[bharath@gmail.com](mailto:bharath@gmail.com)"
}

### Update User
PUT /users/<user_id>
Sample JSON:

{
"name": "Bharath Kumar",
"email": "[bharath123@gmail.com](mailto:bharath123@gmail.com)"
}

### Delete User
DELETE /users/<user_id>

## Sample Output
{
"1": {
"name": "John",
"email": "[john@example.com](mailto:john@example.com)"
}
}

## Learning Outcomes
* Understanding REST APIs
* Working with HTTP Methods (GET, POST, PUT, DELETE)
* Handling JSON data in Flask
* API Testing using Postman
* Basic Backend Development

## Author
G.Bharath Kumar
