<template>
	<UserProfileEdit />
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });
const store = useLoungeGetAppStore();

useSeoMeta({
	title: () => `Profile Edit - ${store.user.profile.name}`,
	description: () =>
		`Profile edit page of ${store.user.profile.name}`,
});
</script>

<style scoped></style>
