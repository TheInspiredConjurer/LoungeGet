<template>
	<AdminDashboard />
</template>

<script setup lang="ts">
useSeoMeta({
	title: "Dashboard"
})
definePageMeta({
	layout: "admin-facing",
	title: "Admin Dashboard",
	breadcrumb: [
		{ label: "Admin", },
		{ label: "Dashboard", to: "/admin/dashboard/" },
	],
});
</script>

<style scoped></style>
