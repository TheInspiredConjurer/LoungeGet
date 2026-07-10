<template>
	<UserProfileHome />
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });
const store = useLoungeGetAppStore();

useSeoMeta({
	title: () => `Profile - ${store.user.profile.first_name} ${store.user.profile.middle_name ?? ''} ${store.user.profile.last_name ?? ''}`,
	description: () =>
		`Profile page of ${store.user.profile.first_name} ${store.user.profile.middle_name ?? ''} ${store.user.profile.last_name ?? ''}`,
});
</script>

<style scoped></style>
