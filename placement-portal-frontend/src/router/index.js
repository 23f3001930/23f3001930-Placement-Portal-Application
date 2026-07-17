import { createRouter, createWebHistory } from 'vue-router'
import LandingView from '../views/LandingView.vue'// so .. goes back to parent class(src) and then it cd to view/landing view.vue
import AdminView from '../views/AdminView.vue' 
import studentView from '../views/StudentView.vue'
import CompanyView from '../views/CompanyView.vue'
import CompanyApplicationsView from '../views/CompanyApplicationsView.vue'
import StudentDrive from '../components/StudentDrive.vue'
const routes = [
  { path: '/', component: LandingView },
  { path: '/admin', component: AdminView }, //see above import AdminView keep it same here
  { path: '/student', component: studentView },
  { path: '/company', component: CompanyView },
  { path: '/company/drive/:id/applications', component: CompanyApplicationsView },
  {path: '/student/company/:id',component: StudentDrive },
  { path: '/:pathMatch(.*)*', redirect: '/' }  // it means whatevr path you are in come back to the same place (chatgpt)
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router