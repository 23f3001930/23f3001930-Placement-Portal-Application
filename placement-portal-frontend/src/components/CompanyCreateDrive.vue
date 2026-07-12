<template>
    <div>
        <h1>Create Drive</h1>
        <form @submit.prevent="createDrive">
            <div>
                <label for="job_title">Job Title:</label>
                <input type="text" id="job_title" v-model="form.job_title" required/>
            </div>
            <div>
                <label for="job_description">Job Description:</label>
                <input type="text" id="job_description" v-model="form.job_description" required/>
            </div>
            <div>
                <label for="package">Package:</label>
                <input type="number" id="package" v-model.number="form.package" required/>
            </div>
            <div>
                <label for="location">Location:</label>
                <input type="text" id="location" v-model="form.location" required/>
            </div>

            <button type="submit">Create Drive</button>

        </form>
    </div>
</template>

<script>
import axios from 'axios'

export default {
    name: 'CompanyCreateDrive',
    data() {
        return {
        form: {
            job_title: '',
            job_description: '',
            package: 0,
            location: '',
        },
        }
    },

    methods: {
        async createDrive() {
            try {
                const token = localStorage.getItem('token')
                await axios.post('http://localhost:5000/api/create/drive', this.form, {
                    headers: {
                       Authorization: `Bearer ${token}`,
                    },
                })
                alert('Drive created successfully!')
                this.form = {
                    job_title: '',
                    job_description: '',
                    package: 0,
                    location: '',
                }
                this.$emit('drive-created')
            } catch (error) {
                console.error('Error creating drive:', error)
                alert('Failed to create drive.')
            }
        },
    },
}
</script>