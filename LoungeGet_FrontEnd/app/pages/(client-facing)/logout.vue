<template>
  <AuthenticationLogout/>
</template>

<script setup lang="ts">
definePageMeta({layout: "default"});
useSeoMeta({
  title: "Log Out",
  description:
    "Log Out",
});

onMounted(() => {
  console.log("inside log out page");


  
})
</script>

<style scoped>

</style>