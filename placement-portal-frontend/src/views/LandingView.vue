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
<div @click="$router.push('/user')">   <!--router pushing to user-->
    User View
</div>
</div>




</template>

<script>
export default {
  name: 'LandingView'
}

</script>