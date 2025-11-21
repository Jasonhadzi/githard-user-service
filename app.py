from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
import os
import sys

# Import custom modules for database interactions
import users_database as usersDB
from config import config

# Initialize Flask application
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure Flask from environment variables
app.config['DEBUG'] = config.flask_debug

def get_mongodb_client():
    """Get MongoDB client using secure connection string from environment variables"""
    try:
        if not config.validate_config():
            raise ValueError("Invalid MongoDB configuration")
        
        connection_string = config.get_mongodb_connection_string()
        client = MongoClient(connection_string, tlsAllowInvalidCertificates=True)
        
        # Test the connection
        client.admin.command('ping')
        return client
        
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        return None

# Test MongoDB connection on startup (but don't exit if it fails)
try:
    test_client = get_mongodb_client()
    if test_client:
        test_client.close()
        print("✓ MongoDB connection successful")
    else:
        print("⚠ MongoDB connection failed, but continuing startup")
except Exception as e:
    print(f"⚠ Failed to connect to MongoDB: {e}")
    print("App will start but database features may not work")

@app.route('/')
def root():
    """Root endpoint"""
    return jsonify({"message": "User Service API", "version": "1.0.0"})

# Route for user login
@app.route('/login', methods=['POST'])
def login():        
    # Extract data from request
    data = request.get_json()
    # Connect to MongoDB
    client = get_mongodb_client()
    if not client:
        return jsonify({'status': 'failure', 'message': 'Database connection error'}), 500
    
    # Attempt to log in the user using the usersDB module
    userId = data.get('userId')
    password = data.get('password')
    
    result = usersDB.login(client, userId, password)
    client.close()

    if result == "success":
        return jsonify({'status': 'success', 'message': 'Login successful'})
    elif result == "wrong_password":
        return jsonify({'status': 'failure', 'message': 'Incorrect password'}), 401
    elif result == "user_not_found":
        return jsonify({'status': 'failure', 'message': 'User not found'}), 404

# Route for adding a new user
@app.route('/add_user', methods=['POST'])
def add_user():
    # Extract data from request
    data = request.get_json()
    # Connect to MongoDB
    client = get_mongodb_client()
    if not client:
        return jsonify({'status': 'failure', 'message': 'Database connection error'}), 500
    
    # Attempt to add the user using the usersDB module
    userId = data.get('userId')
    password = data.get('password')
    result = usersDB.addUser(client, userId, password)
    # Close the MongoDB connection   
    client.close()

    if result == "User added successfully" or result == "Guide to Project Page":
        return jsonify({'status': 'success', 'message': result})
    elif result == "UserId already exists":
        return jsonify({'status': 'failure', 'message': result}), 409

# Route for getting the list of user projects
@app.route('/get_user_projects_list', methods=['POST'])
def get_user_projects_list():
    # Extract data from request
    data = request.get_json()
    # Connect to MongoDB
    client = get_mongodb_client()
    if not client:
        return jsonify({'status': 'failure', 'message': 'Database connection error'}), 500

    # Fetch the user's projects using the usersDB module
    userId = data.get('userId')
    result = usersDB.getUserProjectsList(client, userId)
    # Close the MongoDB connection
    client.close()
    # Return a JSON response
    return jsonify({"status": "success", "projects": result})

# Route for joining a project (updates user's project list)
@app.route('/join_project', methods=['POST'])
def join_project():
    """Add a project to user's project list"""
    data = request.get_json()
    userId = data.get('userId')
    projectId = data.get('projectId')
    
    if not userId or not projectId:
        return jsonify({'status': 'failure', 'message': 'Missing userId or projectId'}), 400
    
    # Connect to MongoDB
    client = get_mongodb_client()
    if not client:
        return jsonify({'status': 'failure', 'message': 'Database connection error'}), 500
    
    result = usersDB.joinProject(client, userId, projectId)
    client.close()
    
    if result == "Project already joined":
        return jsonify({'status': 'failure', 'message': result}), 409
    elif result == "User not found":
        return jsonify({'status': 'failure', 'message': result}), 404
    
    return jsonify({'status': 'success', 'message': result})

# Main entry point for the application
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5004))
    app.run(debug=False, host='0.0.0.0', port=port)

