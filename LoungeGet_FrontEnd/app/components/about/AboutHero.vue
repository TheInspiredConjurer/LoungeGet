<template>
	<div class="relative py-20 md:py-28 overflow-hidden">
		<div
			class="absolute inset-0 bg-linear-to-br from-primary/5 via-transparent to-accent/5" />
		<div class="container relative mx-auto px-6 md:px-0">
			<div class="max-w-3xl mx-auto text-center">
				<h1
					class="text-4xl md:text-5xl lg:text-6xl font-bold tracking-tight mb-6">
					Redefining the
					<span
						class="bg-gradient-primary bg-clip-text text-transparent">
						Airport Experience
					</span>
				</h1>
				<p
					class="text-lg md:text-xl text-muted-foreground mb-8 max-w-2xl mx-auto">
					At LoungeGet, we believe airports shouldn't be
					stressful waiting rooms — they should be
					comfortable, productive, and even enjoyable.
				</p>
				<div
					class="flex flex-col sm:flex-row justify-center gap-4">
					<UButton
						size="lg"
						class="dark:text-gray-200 bg-gradient-primary hover:opacity-90 font-bold focus-visible:opacity-90 transition-opacity duration-200 ease-in-out p-4 justify-center"
						color="info"
						to="/lounges">
						<UIcon
							name="i-lucide-search"
							class="size-8 mr-2" />
						Explore Lounges
					</UButton>
					<UButton
						size="lg"
						variant="outline"
						color="neutral"
						class="dark:text-gray-200 hover:opacity-90 font-bold focus-visible:bg-gray-100 dark:focus-visible:bg-gray-700 transition-all duration-200 ease-in-out p-4 justify-center"
						to="/blogs">
						<UIcon
							name="mdi:book-open-blank-variant-outline"
							class="size-8 mr-2" />
						Read Our Blog
					</UButton>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
