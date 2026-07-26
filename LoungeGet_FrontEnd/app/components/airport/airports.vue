<template>
	<div class="min-h-screen w-full mx-auto bg-background">
		<section id="airports-hero">
			<AirportAirportsHero />
		</section>

		<section id="most_popular_airports">
			<AirportMostPopularAirports />
		</section>

		<section id="trending_airports">
			<AirportTrendingAirports />
		</section>

		<section id="recently_added_airports">
			<AirportRecentlyAddedAirports />
		</section>

		<section id="search_airport">
			<AirportSearch />
		</section>

		<!-- Airport Activity Posts -->
		<section id="airport_updates">
			<AirportUpdates />
		</section>
	</div>
</template>

<script setup lang="ts">
const store=useLoungeGetAppStore();
</script>

<style scoped></style>
