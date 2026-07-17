<template>
  <div>
    <header>
      <h2>Company Dashboard</h2>
      <button @click="logout">Logout</button>
    </header>

    <nav>
      <button
        @click="activeTab='drives'"
        :class="{ active: activeTab==='drives' }">
        Drives
      </button>

      <button
        @click="activeTab='createDrive'"
        :class="{ active: activeTab==='createDrive' }">
        Create Drive
      </button>
    </nav>

    <main>
      <CompanyDrives
        v-if="activeTab==='drives'"
      />

      <CompanyCreateDrive
        v-if="activeTab==='createDrive'"
      />
    </main>

  </div>
</template>

<script>
import CompanyDrives from '../components/CompanyDrives.vue'
import CompanyCreateDrive from '../components/CompanyCreateDrive.vue'

export default{
  name:'CompanyDashboard',

  components:{
    CompanyDrives,
    CompanyCreateDrive
  },   

  data(){
    return{
      activeTab:'drives'
    }
  },

  methods:{
    logout(){
      localStorage.removeItem('token')
      this.$router.push('/')
    }
  }
}
</script>