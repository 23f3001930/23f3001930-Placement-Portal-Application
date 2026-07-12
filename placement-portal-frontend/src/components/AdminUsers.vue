<template>
  <div>

    <h3>Students</h3>
    <table border="1">
      <tr>
        <th>ID</th>
        <th>Username</th>
        <th>Email</th>
        <th>Role</th>
        <th>Delete</th>
      </tr>

      <tr v-for="user in users.filter(user => user.role === 'student')" :key="user.id">
        <td>{{ user.id }}</td>
        <td>{{ user.username }}</td>
        <td>{{ user.email }}</td>
        <td>{{ user.role }}</td>

        <td>
          <button @click="deleteStudent(user.id)">
            Delete
          </button>
        </td>
      </tr>
    </table>

    <br>

    <h3>Companies</h3>
    <table border="1">
      <tr>
        <th>ID</th>
        <th>Username</th>
        <th>Email</th>
        <th>Role</th>
        <th>Status</th>
        <th>Approve</th>
        <th>Delete</th>
      </tr>

      <tr v-for="user in users.filter(user => user.role === 'company')" :key="user.id">
        <td>{{ user.id }}</td>
        <td>{{ user.username }}</td>
        <td>{{ user.email }}</td>
        <td>{{ user.role }}</td>
        <td>{{ user.status }}</td>

        <td>
          <button
            v-if="user.status === 'Pending'"
            @click="approveCompany(user.id)">
            Approve
          </button>
        </td>

        <td>
          <button @click="deleteCompany(user.id)">
            Delete
          </button>
        </td>
      </tr>
    </table>

  </div>
</template>
<script>
import axios from 'axios'

export default {
  name: 'AdminUsers',
  data() {
    return {
      users: [],
    }
  },
  methods: {
    async fetchUserDetails() {
      const token = localStorage.getItem('admin_token')
      const res = await axios.get('http://localhost:5000/api/get-data', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })
      console.log('User Details response:', res.data)
      this.users = res.data || []
    },
    async deleteStudent(id) {
      const token = localStorage.getItem('admin_token')

      await axios.delete(
        `http://localhost:5000/api/delete/student/${id}`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchUserDetails()
    },
    async approveCompany(id) {
      const token = localStorage.getItem('admin_token')

      await axios.put(
        `http://localhost:5000/api/company/${id}/approve`,
        {},
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchUserDetails()
    },

    async deleteCompany(id) {
      const token = localStorage.getItem('admin_token')

      await axios.delete(
        `http://localhost:5000/api/delete/company/${id}`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchUserDetails()
    },
  },

  mounted() {
    this.fetchUserDetails()
  },
}
</script>