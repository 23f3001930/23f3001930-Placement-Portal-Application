<template>
<div>

<div>
<div @click="$router.push('/admin')">
    Admin View
</div>
</div>

<div>
<div @click="$router.push('/company')">   <!--router pushing to user-->
    Company View
</div>
</div>

</div>

<div>
<div @click="$router.push('/Student')">   <!--router pushing to user-->
    Student View
</div>
</div>




</template>

<script>
export default {
  name: 'LandingView'
}

</script>
