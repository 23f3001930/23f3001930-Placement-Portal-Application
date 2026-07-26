<template>
  <div>
    <h1>Admin Login</h1>
    <form @submit.prevent="handleLogin">
      <div>
        <label for="email">email:</label>
        <input type="text" id="email" name="email" v-model="form.email" required />
      </div>
      <div>
        <label for="password">Password:</label>
        <input type="password" id="password" name="password" v-model="form.password" required />
      </div>
      <button type="submit">Login</button>
      <button @click="goHome"> Back to Home</button>
    </form>
  </div>
</template>

<script>
import axios from 'axios'
export default {
  name: 'AdminLogin',
  data() {
    return {
      form: {
        email: '',
        password: '',
      },
    }
  },
  methods: {
    async handleLogin() {
      try {
        const response = await axios.post('http://localhost:5000/api/admin/login', this.form) //this form will get the data 
        console.log('Admin Login response:', response.data)   //console we can show the data here 
        localStorage.setItem('admin_token', response.data.data.access_token)   //imp token will be used in checking dashboard side and other 
        this.$emit('logged-in')                         //so we will keep it in local storage or session storage     . set item and then  name will be admin_token  
      } catch (error) {                                   // then set it to access_token
        console.error('Admin Login error:', error)
        alert(error.response.data.message)
      }
    },
    goHome() {
      this.$router.push('/')
    }
  },
}
</script>