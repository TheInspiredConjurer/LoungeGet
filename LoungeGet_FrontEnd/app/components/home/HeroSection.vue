<template>
	<div
		class="relative min-h-screen overflow-hidden bg-gradient-hero">
		<div
			class="absolute inset-0 opacity-30 dark:opacity-30">
			<NuxtImg
				src="/hero-lounges.jpeg"
				class="size-full object-cover" />
		</div>

		<div
			class="absolute sm:py-20 lg:py-32 mx-auto px-4 sm:px-0 min-w-full">
			<div
				class="max-w-4xl mx-auto text-center space-y-8 animate-fade-in">
				<div
					class="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-secondary/30 text-white dark:text-gray-200 text-sm font-extrabold select-none text-wrap">
					<span
						class="size-2 rounded-full bg-info-500 animate-pulse" />
					Discover Premium Airport Lounges Worldwide
				</div>

				<h1
					class="text-4xl md:text-6xl font-bold text-foreground leading-tight">
					Find Your Perfect
					<span
						class="block bg-gradient-primary bg-clip-text text-transparent mt-2">
						Airport Lounge Experience
					</span>
				</h1>

				<p
					class="text-lg md:text-xl text-muted-foreground max-w-2xl mx-auto">
					Access premium lounges at over 1,000 airports
					worldwide. Compare amenities, view ratings, and
					make your travel experience unforgettable.
				</p>

				<div class="pt-4">
					<ClientOnly>
						<HomeSearchBar />
						<template #fallback>
							<SkeletonsHomeSearchBarSkeleton />
						</template>
					</ClientOnly>
				</div>
			</div>

			<div class="mt-12 lg:mt-8">
				<AirportPopularAirportsList />
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
</script>

<style scoped></style>
