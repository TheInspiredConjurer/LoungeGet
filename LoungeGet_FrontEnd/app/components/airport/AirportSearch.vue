<template>
	<section class="bg-muted/30 py-16">
		<div
			class="container py-16 px-4 sm:px-6 lg:px-14 mx-auto my-12">
			<div
				class="flex flex-col items-center justify-center mb-8 gap-10">
				<h2
					class="text-2xl md:text-3xl font-medium text-info dark:text-foreground">
					Can't find what you are looking for?
				</h2>
				<UButton
					variant="subtle"
					color="info"
					href="/airports/search"
					size="xl"
					class="text-2xl p-6 font-bold focus-visible:outline-none focus-visible:ring-2 focus-visible:bg-info/20 dark:focus-visible:bg-info/30 dark:focus-visible:text-gray-100 transition-all duration-200 ease-in-out"
					aria-label="Advanced Airport Search">
					Advanced Search
				</UButton>
			</div>
		</div>
	</section>
</template>

<script setup></script>

<style scoped></style>
