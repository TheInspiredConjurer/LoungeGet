<template>
	<UserProfileEdit />
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });
const store = useLoungeGetAppStore();

useSeoMeta({
	title: () => `Profile Edit - ${store.profile.first_name} ${store.profile.middle_name ?? ''} ${store.profile.last_name ?? ''}`,
	description: () =>
		`Profile edit page of ${store.profile.first_name} ${store.profile.middle_name ?? ''} ${store.profile.last_name ?? ''}`,
});
</script>

<style scoped></style>
