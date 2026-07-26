<template>
  <div>

    <header>
      <h2>Student Dashboard</h2>
      <button @click="logout">Logout</button>
    </header>
    <button @click="viewHistory">
        Placement History
    </button>
    <h3>Companies</h3>

    <table border="1">
      <thead>
        <tr>
          <th>ID</th>
          <th>Company Name</th>
          <th>Action</th>
        </tr>
        </thead>
        <tbody>
        <tr v-for="company in companies" :key="company.id">
          <td>{{ company.id }}</td>
          <td>{{ company.username }}</td>

          <td>
            <button @click="viewCompany(company.id)">
              View Drive
            </button>
          </td>
        </tr>
        </tbody>
    </table>

    <br>

    <h3>Applied Drives</h3>

    <table border="1">
      <thead>
        <tr>
          <th>ID</th>
          <th>Drive Name</th>
          <th>Company</th>
          <th>Date</th>
          <th>Status</th>
        </tr>
        <tr v-for="application in applications" :key="application.id">
          <td>{{ application.id }}</td>
          <td>{{ application.job_title }}</td>
          <td>{{ application.company_name }}</td>
          <td>{{ application.applied_date }}</td>
          <td>{{ application.status }}</td>
        </tr> 
        </thead>
    </table>

  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'StudentDashboard',

  data() {
    return {
      companies: [],
      applications: [],
    }
  },

  methods: {
    async fetchCompanies() {
      const token = localStorage.getItem('token')

      const res = await axios.get(
        'http://localhost:5000/api/student/companies',
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.companies = res.data
    },

    async fetchApplications() {
      const token = localStorage.getItem('token')

      const res = await axios.get(
        'http://localhost:5000/api/student/applications',
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.applications = res.data
    },

    viewCompany(id) {
      this.$router.push(`/student/company/${id}`)
    },

    viewApplication(id) {
      this.$router.push(`/student/application/${id}`)
    },

    logout() {
      localStorage.removeItem('token')
      this.$router.push('/')
    },
    viewHistory() {
      this.$router.push('/student/applicationhistory')
    },
  },
  
  mounted() {
    this.fetchCompanies()
    this.fetchApplications()
  },
}
</script>