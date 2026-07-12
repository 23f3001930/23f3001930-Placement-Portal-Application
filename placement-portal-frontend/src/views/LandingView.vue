<template>
<div>

<div>
<div @click="$router.push('/admin')">
    Admin View
</div>
</div>

<div>
<div @click="$router.push('/company')">   <!--router pushing to user-->
    Company View
</div>
</div>

</div>

<div>
<div @click="$router.push('/Student')">   <!--router pushing to user-->
    Student View
</div>
</div>




</template>

<script>
export default {
  name: 'LandingView'
}

</script>


@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    if user and check_password_hash(user.password, data['password']):
        access_token = create_access_token(identity=user.id, additional_claims={'role': user.role})  #flask_jwt_extended   for user id it will create some token 
        return jsonify({'message': 'Login successful', 'data': {'username': user.username, 'email': user.email, 'role': user.role, 'access_token': access_token}}), 200
    else:
        return jsonify({'message': 'Invalid email or password'}), 401
