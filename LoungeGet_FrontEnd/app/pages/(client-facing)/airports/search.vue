<template>
	<section id="airport_search_cta">
    <AirportSearchCTA/>
  </section>

  <section id="airport_search_box">
    <AirportSearchBox/>
  </section>
</template>

<script setup lang="ts">
definePageMeta({ layout: "client-facing" });

useSeoMeta({
	title: "Airports - Advanced Search",
	description: "Search for airports using custom options",
});
</script>

<style scoped></style>
