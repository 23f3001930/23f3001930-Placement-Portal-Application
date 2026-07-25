<template>
  <div>
    <h2>Received Applications</h2>
    <table border="1">
      <thead>
        <tr>
          <th>Student Name</th>
          <th>Student Email</th>
          <th>Department</th>
          <th>CGPA</th>
          <th>Year</th>
          <th>Resume</th>
          <th>Status</th>
          <th>Select</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="application in application_details" :key="application.id">
          <td>{{ application.student_name }}</td>
          <td>{{ application.student_email }}</td>
          <td>{{ application.department }}</td>
          <td>{{ application.cgpa }}</td>
          <td>{{ application.year }}</td>

          <td>
            <button @click="viewResume(application.resume)">
              View Resume
            </button>
          </td>
          <td>{{ application.status }}</td>
          <td>
            <div class="dropdown">
              <button class="btn btn-secondary dropdown-toggle" type="button" data-bs-toggle="dropdown"
                aria-expanded="false">
                Select
              </button>
              <ul class="dropdown-menu">
                <li>
                  <button class="dropdown-item" type="button" @click="updateStatus(application.id, 'Shortlisted')">
                    Shortlisted
                  </button>
                </li>

                <li>
                  <button class="dropdown-item" type="button" @click="updateStatus(application.id, 'Selected')">
                    Selected
                  </button>
                </li>

                <li>
                  <button class="dropdown-item" type="button" @click="updateStatus(application.id, 'Rejected')">
                    Rejected
                  </button>
                </li>
              </ul>
            </div>
          </td>
        </tr>
      </tbody>
    </table>
    <button @click="goBack"> Go Back </button>

  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'CompanyApplications',

  data() {
    return {
      application_details: [],
    }
  },

  methods: {
    async fetchApplicationDetails() {
      const token = localStorage.getItem('token')
      const drive_id = this.$route.params.id

      const res = await axios.get(
        `http://localhost:5000/api/drive/${drive_id}/applications`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.application_details = res.data
    },

    viewResume(resume) {
      window.open(
        `http://localhost:5000/static/resumes/${resume}`,
        '_blank'
      )
    },

    async updateStatus(id, status) {
      const token = localStorage.getItem('token')

      await axios.put(
        `http://localhost:5000/api/company/application/${id}/status`,
        {
          status: status,
        },
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      alert('Application status updated successfully')

      this.fetchApplicationDetails()
    },
    goBack() {  this.$router.back()   }
  },

  mounted() {
    this.fetchApplicationDetails()
  },
}
</script>