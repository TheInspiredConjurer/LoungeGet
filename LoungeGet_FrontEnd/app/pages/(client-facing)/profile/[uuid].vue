<template>
  <UserProfileHome/>
</template>

<script setup lang="ts">
definePageMeta({layout: "client-facing"});

onMounted(() => {
	console.log("Profile Component Mounted");
});
// useSeoMeta({
// 	title: () => `Profile - ${profileName.value}`,
// 	description: () => `Profile page of ${profileName.value}`,
// });
</script>

<style scoped>

</style>