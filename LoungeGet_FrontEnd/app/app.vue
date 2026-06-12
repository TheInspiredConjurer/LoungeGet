<template>
	<UApp :toaster="Mytoaster">
		<NuxtLayout>
			<NuxtPage />
		</NuxtLayout>
	</UApp>
</template>

<script setup lang="ts">
import type { ToasterProps } from "@nuxt/ui";
const Mytoaster: ToasterProps = { position: "top-center" };

useSeoMeta({
	titleTemplate: (title) =>
		title
			? `${title} | LoungeGet`
			: "LoungeGet - Your one-stop destination to get premium lounges",
	description:
		"Discover and manage premium airport lounges worldwide with LoungeGet. Find the best lounges, amenities, real traveler reviews, airport guides, and insider travel tips to elevate every journey.",
	ogSiteName: "LoungeGet",
	ogType: "website",
	twitterCard: "summary_large_image",
	
});
</script>
