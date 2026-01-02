<template>
	<section id="hero-section">
		<HeroSection />
	</section>
	<section id="featured_lounges">
		<LoungeFeaturedLounges />
	</section>
	<section id="business_stats">
		<BusinessStats />
	</section>
	<section id="testimonials">
		<Testimonials />
	</section>
	<section id="call_to_action">
		<CTA />
	</section>
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });
</script>

<style scoped></style>
