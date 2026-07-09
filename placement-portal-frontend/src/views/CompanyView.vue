<<template>
  <div>
    <div v-if ="!isloggedIn">
      <CompanyLogin @logged-in="handleCompanyLogin" />
    </div>
    <div v-else>
      <AdminDashboard />
    </div>

  </div>

</template>

<script>
import CompanyDashboard from '@/components/CompanyDashboard.vue';
import CompanyLogin from '../components/CompanyLogin.vue'
export default {
  name: 'CompanyView',
  components: {
    CompanyLogin,
    CompanyDashboard,
    
  },
  data () {
    return {
      isLoggedIn: false,
      showRegister: true
    }
  },
  methods: {
    handleRegistration() {
      this.showRegister = false;
      this.isLoggedIn = true;
    },
    handlelogin() {
      this.isLoggedIn = true;
    }
  }
}
</script>