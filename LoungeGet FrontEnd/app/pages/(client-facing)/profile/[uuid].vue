<template>
  <UserProfileHome/>
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });


const profileName=ref('Ramyak Rohan Mohanty')

useSeoMeta({
	title: () => `Profile - ${profileName.value}`,
	description: () => `Profile page of ${profileName.value}`,
});
</script>

<style scoped>

</style>