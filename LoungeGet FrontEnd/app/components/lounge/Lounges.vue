<template>
	<div class="min-h-screen w-full mx-auto bg-background">
		<section id="lounges-hero">
			<LoungeHero />
		</section>

		<ClientOnly>
			<section id="lounges-searchbar-and-results">
				<LoungeSearchBarAndResultsGrid />
			</section>
		</ClientOnly>
	</div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
