from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, User, Company, Drive, Application
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity, get_jwt
from flask_caching import Cache
from datetime import datetime
import os
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placement.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  
app.config['JWT_SECRET_KEY'] = 'your_jwt_secret_key'
app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_URL'] = 'redis://localhost:6379/0'  #we have to tell the host where it runs 

CORS(app)

db.init_app(app)

jwt = JWTManager(app)
   #caches all have marks anf timeout 60 vaches in any one def gives marks   @cache.cashed(timeout=60)   this where ever the get is there not post
cache = Cache(app)



@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if User.query.filter_by(email=data['email']).first():   #it check if that user is in the database or not 
        return jsonify({'message': 'email already exists'}), 400
    
    user = User(
        username=data['username'],
        email=data['email'],
        password=generate_password_hash(data['password']),
        role='student',
        status='Approved',
        department=data['department'],
        cgpa=data['cgpa'],
        year=data['year']
        )
    db.session.add(user)
    db.session.commit()
    return jsonify({'message': 'User registered successfully'}), 200
 
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    if user and check_password_hash(user.password, data['password']):
        access_token = create_access_token(identity=user.id, additional_claims={'role': user.role})  #flask_jwt_extended   for user id it will create some token 
        return jsonify({'message': 'Login successful', 'data': {'username': user.username, 'email': user.email, 'role': user.role, 'access_token': access_token}}), 200
    else:
        return jsonify({'message': 'Invalid email or password'}), 401

@app.route('/api/company/register', methods=['POST'])
def company_register():
    data = request.get_json()
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'email already exists'}), 400

    user = User(
    username=data['username'],
    email=data['email'],
    password=generate_password_hash(data['password']),
    role='company',
    status='Pending'
    )
    db.session.add(user)
    db.session.flush()   # Get user.id before commit

    # Create Company
    company = Company(
        user_id=user.id,
        username=data['username'],
        hr_contact=data['hr_contact'],
        website=data['website']
    )

    db.session.add(company)
    db.session.commit()

    return jsonify({'message': 'Company registered successfully'}), 201

@app.route('/api/company/login', methods=['POST'])
def company_login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    if not user or not check_password_hash(user.password, data['password']):
        return jsonify({'message': 'Invalid email or password'}), 401

    if user.role != 'company':
        return jsonify({'message': 'Invalid company account'}), 401

    if user.status != 'Approved':
        return jsonify({'message': 'Admin has not approved your account yet!'}), 401
    if user and check_password_hash(user.password, data['password']):
        access_token = create_access_token(identity=user.id,additional_claims={'role': user.role})
        return jsonify({'message': 'Company login successful','data': {'username': user.username,'email': user.email,'role': user.role,'access_token': access_token}}), 200
    
@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()

    if user and check_password_hash(user.password, data['password']) and user.role == 'admin':
        access_token = create_access_token(identity=user.id, additional_claims={'role': user.role})
        return jsonify({'message': 'Admin login successful', 'data': {'username': user.username, 'email': user.email, 'role': user.role, 'access_token': access_token}}), 200
    else:
        return jsonify({'message': 'Invalid admin credentials'}), 401

@app.route('/api/delete/student/<int:user_id>', methods=['DELETE'])  #soft delete
@jwt_required()
def delete_student(user_id):
    if get_jwt().get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403

    student = User.query.get(user_id)
    if not student or student.is_deleted:
        return jsonify({'message': 'Student not found'}), 404

    student.is_deleted = True
    db.session.commit()

    return jsonify({'message': 'Student deleted successfully'}), 200

@app.route('/api/company/<int:user_id>/approve', methods=['PUT'])
@jwt_required()
def approve_company(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'message': 'Company not found'}), 404
    if user.role != 'company':
        return jsonify({'message': 'Invalid company account'}), 400
    user.status = 'Approved'
    db.session.commit()
    return jsonify({'message': 'Company approved successfully'}), 200

@app.route('/api/delete/company/<int:user_id>', methods=['DELETE'])  #soft delete
@jwt_required()
def delete_company(user_id):
    if get_jwt().get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403

    company = User.query.get(user_id)
    if not company or company.is_deleted:   
        return jsonify({'message': 'Company not found'}), 404

    company.is_deleted = True 
    db.session.commit()

    return jsonify({'message': 'Company deleted successfully'}), 200

@app.route('/api/create/drive', methods=['POST'])
@jwt_required()
def create_drive():
    if get_jwt().get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403
    data = request.get_json()
    user_id = get_jwt_identity()
    company = Company.query.filter_by(user_id=user_id).first()
    if not company:
        return jsonify({'message': 'Company not found'}), 404
    drive = Drive(
        company_id=company.id,
        job_title=data['job_title'],
        job_description=data['job_description'],
        package=data['package'],
        location=data['location'],
        status='Pending'
    )
    db.session.add(drive)
    db.session.commit()

    return jsonify({'message': 'Drive created successfully'}), 201

@app.route('/api/company/drives', methods=['GET'])
@jwt_required()
def company_drives():
    if get_jwt().get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403

    user_id = get_jwt_identity()
    company = Company.query.filter_by(user_id=user_id).first()

    drives = Drive.query.filter_by(company_id=company.id).all()

    data = []
    for drive in drives:
        drive_data = {
            'id': drive.id,
            'job_title': drive.job_title,
            'job_description': drive.job_description,
            'package': drive.package,
            'location': drive.location,
            'status': drive.status
        }
        data.append(drive_data)

    return jsonify(data), 200

@app.route('/api/update/drive/<int:drive_id>', methods=['PUT'])
@jwt_required()
def update_drive(drive_id):
    if get_jwt().get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403

    drive = Drive.query.get(drive_id)
    if not drive:
        return jsonify({'message': 'Drive not found'}), 404

    data = request.get_json()
    drive.job_title = data['job_title']
    drive.job_description = data['job_description']
    drive.package = data['package']
    drive.location = data['location']

    db.session.commit()

    return jsonify({'message': 'Drive updated successfully'}), 200

@app.route('/api/drive/<int:drive_id>/complete', methods=['PUT'])
@jwt_required()
def complete_drive(drive_id):
    if get_jwt().get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403

    drive = Drive.query.get(drive_id)

    if not drive:
        return jsonify({'message': 'Drive not found'}), 404

    drive.status = 'Complete'
    db.session.commit()

    return jsonify({'message': 'Drive completed successfully'}), 200


@app.route('/api/drive/<int:drive_id>/applications', methods=['GET'])
@jwt_required()
def drive_applications(drive_id):
    if get_jwt().get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403
    applications = Application.query.filter_by(drive_id=drive_id).all()
    data = []
    for application in applications:
        application_data = {
            'id': application.id,
            'student_name': application.user.username,
            'student_email': application.user.email,
            'department': application.user.department,
            'cgpa': application.user.cgpa,
            'year': application.user.year,
            'resume': application.user.resume,
            'status': application.status
        }
        data.append(application_data)
    return jsonify(data), 200

@app.route('/api/company/application/<int:application_id>/status', methods=['PUT'])
@jwt_required()
def update_application_status(application_id):
    if get_jwt().get('role') != 'company':
        return jsonify({'message': 'Company access required'}), 403

    data = request.get_json()

    application = Application.query.get(application_id)

    if not application:
        return jsonify({'message': 'Application not found'}), 404

    application.status = data['status']

    db.session.commit()

    return jsonify({
        'message': 'Application status updated successfully'
    }), 200

@app.route('/api/student/companies', methods=['GET'])
@jwt_required()
def student_companies():
    if get_jwt().get('role') != 'student':
        return jsonify({'message': 'Student access required'}), 403
    users = User.query.filter_by(
        role='company',
        status='Approved',
        is_deleted=False
    ).all()
    data = []
    for user in users:
        company = Company.query.filter_by(user_id=user.id).first()
        if company:
            company_data = {
                'id': company.id,
                'username': company.username
            }

            data.append(company_data)
    return jsonify(data), 200



@app.route('/api/student/applications', methods=['GET'])
@jwt_required()
def student_applications():
    if get_jwt().get('role') != 'student':
        return jsonify({'message': 'Student access required'}), 403
    user_id = get_jwt_identity()
    applications = Application.query.filter_by(user_id=user_id).all()
    data = []
    for application in applications:
        application_data = {
            'id': application.id,
            'job_title': application.drive.job_title,
            'company_name': application.drive.company.username,
            'applied_date': application.applied_date,
            'status': application.status
        }
        data.append(application_data)
    return jsonify(data), 200

@app.route('/api/student/viewdrive/<int:company_id>', methods=['GET'])
@jwt_required()
def student_viewdrive(company_id):
    if get_jwt().get('role') != 'student':
        return jsonify({'message': 'Student access required'}), 403
    drives = Drive.query.filter_by(company_id=company_id,status='Pending').all()
    data = []
    for drive in drives:
        drive_data = {
            'id': drive.id,
            'job_title': drive.job_title,
            'job_description': drive.job_description,
            'package': drive.package,
            'location': drive.location,
            'status': drive.status
        }
        data.append(drive_data)
    return jsonify(data), 200

@app.route('/api/student/apply/<int:drive_id>', methods=['POST'])
@jwt_required()
def student_apply(drive_id):
    if get_jwt().get('role') != 'student':
        return jsonify({'message': 'Student access required'}), 403
    user_id = get_jwt_identity()
    application = Application.query.filter_by(user_id=user_id,drive_id=drive_id).first()
    if application:
        return jsonify({'message': 'Already applied'}), 400
    application = Application(
        user_id=user_id,
        drive_id=drive_id,
        applied_date=datetime.now(),
        status='Applied')
    db.session.add(application)
    db.session.commit()
    return jsonify({'message': 'Successfully applied to the drive'}), 201

@app.route('/api/student/resume', methods=['POST'])
@jwt_required()
def upload_resume():
    if get_jwt().get('role') != 'student':
        return jsonify({'message': 'Student access required'}), 403
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    resume = request.files['resume']
    filename = resume.filename
    resume.save(os.path.join('static/resumes', filename))
    user.resume = filename
    db.session.commit()
    return jsonify({'message': 'Resume uploaded successfully'}), 200
@app.route('/api/get-data', methods=['GET'])
@jwt_required()
def get_data():
    
    users = User.query.filter_by(is_deleted=False).all()
    data = []
    for user in users:
        user_data = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'role': user.role,   
            'status':user.status
            }
        data.append(user_data)
    return jsonify(data)

if __name__ == '__main__':
    with app.app_context(): 
        db.create_all()
        if not User.query.filter_by(username='admin').first():     # admin dont need regitration 
            admin = User(username='admin', email='admin@gmail.com', password=generate_password_hash('admin'), role='admin')
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True)