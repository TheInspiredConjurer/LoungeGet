<template>
	<UserProfileHome />
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });
const store = useLoungeGetAppStore();

useSeoMeta({
	title: () => `Profile - ${store.user.profile.name}`,
	description: () =>
		`Profile page of ${store.user.profile.name}`,
});
</script>

<style scoped></style>
