<template>
  <div>
    <h4>Total Students: {{ totalStudents }}</h4>
    <h4>Students</h4>
    <table border="1">
      <thead>
      <tr>
        <th>ID</th>
        <th>Username</th>
        <th>Email</th>
        <th>Role</th>
        <th>Blacklist</th>
      </tr>
      </thead>
      <tbody>
      <tr v-for="user in users.filter(user => user.role === 'student')" :key="user.id">
        <td>{{ user.id }}</td>
        <td>{{ user.username }}</td>
        <td>{{ user.email }}</td>
        <td>{{ user.role }}</td>

        <td>
          <button @click="blacklistStudent(user.id)">
            Blacklist
          </button>
        </td>
      </tr>
        </tbody>

    </table>

    <br>
    <h4>Total Companies: {{ totalCompanies }}</h4>
    <h4>Companies</h4>
    <table border="1">
      <thead>
      <tr>
        <th>ID</th>
        <th>Username</th>
        <th>Email</th>
        <th>Role</th>
        <th>Status</th>
        <th>Action</th>
        <th>Blacklist</th>
      </tr>
      </thead>
      <tbody>
      <tr v-for="user in users.filter(user => user.role === 'company')" :key="user.id">
        <td>{{ user.id }}</td>
        <td>{{ user.username }}</td>
        <td>{{ user.email }}</td>
        <td>{{ user.role }}</td>
        <td>{{ user.status }}</td>

        <td>
          <div v-if="user.status === 'Pending'" class="dropdown">
            <button
              class="btn btn-secondary dropdown-toggle"
              type="button"
              id="dropdownMenuButton1"
              data-bs-toggle="dropdown"
              aria-expanded="false">

              Action
            </button>
            <ul class="dropdown-menu" aria-labelledby="dropdownMenuButton1">
              <li>
                <a class="dropdown-item" href="#" @click.prevent="approveCompany(user.id)">
                  Approve
                </a>
              </li>
              <li>
                <a class="dropdown-item" href="#" @click.prevent="rejectCompany(user.id)">
                  Reject
                </a>
              </li>
            </ul>
          </div>
          <span v-else>
            {{ user.status }}
          </span>
        </td>
        <td>
          <button @click="blacklistCompany(user.id)">
            Blacklist
          </button>
        </td>
      </tr>
      </tbody>
    </table>
    <h4>Total Placement Drives: {{ totalDrives }}</h4>
    <h4>Drives</h4>
    <table border="1">
      <thead>
      <tr>
        <th>ID</th>
        <th>Company Name</th>
        <th>Job Title</th>
        <th>Package</th>
        <th>Location</th>
        <th>Status</th>
        <th>Action</th>
        <th>Blacklist</th>
      </tr>
      </thead>
      <tbody>
      <tr v-for="drive in drives" :key="drive.id">
        <td>{{ drive.id }}</td>
        <td>{{ drive.company_name }}</td>
        <td>{{ drive.job_title }}</td>
        <td>{{ drive.package }}</td>
        <td>{{ drive.location }}</td>
        <td>{{ drive.status }}</td>

        <td>
          <div v-if="drive.approval === 'Pending'" class="dropdown">
            <button
              class="btn btn-secondary dropdown-toggle"
              type="button"
              id="dropdownMenuButton1"
              data-bs-toggle="dropdown"
              aria-expanded="false">
              Action
            </button>

            <ul class="dropdown-menu" aria-labelledby="dropdownMenuButton1">

              <li>
                <a class="dropdown-item" href="#" @click.prevent="approveDrive(drive.id)">
                  Approve
                </a>
              </li>

              <li>
                <a class="dropdown-item" href="#" @click.prevent="rejectDrive(drive.id)">
                  Reject
                </a>
              </li>

            </ul>

          </div>

          <span v-else>
            {{ drive.approval }}
          </span>

        </td>

        <td>
          <button @click="blacklistDrive(drive.id)">
            Blacklist
          </button>
        </td>
      </tr>
      </tbody>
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
      drives: []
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
    async blacklistStudent(id) {
      const token = localStorage.getItem('admin_token')

      await axios.delete(
        `http://localhost:5000/api/blacklist/student/${id}`,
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

    async rejectCompany(id) {
      const token = localStorage.getItem('admin_token')

      await axios.put(
        `http://localhost:5000/api/company/${id}/reject`,
        {},
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchUserDetails()
    },

    async blacklistCompany(id) {
      const token = localStorage.getItem('admin_token')

      await axios.delete(
        `http://localhost:5000/api/blacklist/company/${id}`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchUserDetails()
    },
    async fetchDriveDetails() {
      const token = localStorage.getItem('admin_token')

      const res = await axios.get(
        'http://localhost:5000/api/admin/drives',
        {
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      )

      console.log('Drive Details response:', res.data)
      this.drives = res.data || []
    },
    async approveDrive(id) {
      const token = localStorage.getItem('admin_token')

      await axios.put(
        `http://localhost:5000/api/drive/${id}/approve`,
        {},
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchDriveDetails()
    },
    async rejectDrive(id) {
      const token = localStorage.getItem('admin_token')

      await axios.put(
        `http://localhost:5000/api/drive/${id}/reject`,
        {},
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchDriveDetails()
    },
    async blacklistDrive(id) {
      const token = localStorage.getItem('admin_token')

      await axios.delete(
        `http://localhost:5000/api/blacklist/drive/${id}`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      this.fetchDriveDetails()
    }


  },

  computed: {
    totalStudents() {
      return this.users.filter(user => user.role === 'student').length
    },

    totalCompanies() {
      return this.users.filter(user => user.role === 'company').length
    },

    totalDrives() {
      return this.drives.length
    }
  },


  mounted() {
    this.fetchUserDetails()
    this.fetchDriveDetails()
  },
}
</script>