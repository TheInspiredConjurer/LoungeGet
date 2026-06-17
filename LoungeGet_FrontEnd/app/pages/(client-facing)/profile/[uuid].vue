<template>
	<UserProfileHome />
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });
import {useLoungeGetAppStore} from "@/store/LoungetStore";
const store=useLoungeGetAppStore();

useSeoMeta({
	title: () => `Profile - ${store.user.profile.name}`,
	description: () => `Profile page of ${store.user.profile.name}`,
});


onMounted(() => {
	console.log(store.$state.isAuthenticated);
})
</script>

<style scoped></style>
