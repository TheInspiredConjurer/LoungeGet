<template>
	<div class="min-h-screen w-full mx-auto bg-background">
		<section id="lounges-hero">
			<LoungeHero />
		</section>

		<section id="lounges-searchbar-and-results">
			<ClientOnly fallback="loading lounges...">
				<LoungeSearchBarAndResultsGrid />
			</ClientOnly>
		</section>
	</div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
