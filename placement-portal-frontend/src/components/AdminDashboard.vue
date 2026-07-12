<template>
  <div>
    <header>
      <h2>Admin Dashboard</h2>
      <button @click="logout()">Logout</button>
    </header>
    <nav>               <!-- mske it active-->

      <button @click="activeTab = 'users'" :class="{ active: activeTab === 'users' }">Users</button>

    </nav>
    <main>

      <AdminUsers v-if="activeTab === 'users'" />

    </main>
    <div></div>
    
  </div>
</template>
<script>

import AdminUsers from '../components/AdminUsers.vue';

export default {
  name: 'AdminDashboard',
  components: { AdminUsers },

  data() {
    return {
      activeTab: 'users',
      // Add any necessary data properties here
    }
  },
  methods: {

    logout() {
      localStorage.removeItem('admin_token');
      this.$router.push('/');
    }
  }
}
</script>