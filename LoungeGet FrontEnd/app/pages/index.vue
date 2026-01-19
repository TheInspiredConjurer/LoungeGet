<template>
	<section id="hero-section">
		<HomeHeroSection />
	</section>
	<section id="featured_lounges">
		<LoungeFeaturedLounges />
	</section>
	<section id="business_stats">
		<HomeBusinessStats />
	</section>
	<section id="testimonials">
		<HomeTestimonials />
	</section>
	<section id="call_to_action">
		<HomeCTA />
	</section>
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });
</script>

<style scoped></style>
