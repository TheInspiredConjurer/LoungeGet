<template>
	<div
		class="min-h-screen flex items-center justify-center bg-linear-to-br from-background via-background to-muted/30 px-6">
		<div class="max-w-lg w-full text-center">
			<!-- Logo -->
			<NuxtLink
				to="/"
				class="inline-flex items-center gap-2 mb-8 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 hover:bg-info/10 transition-all duration-200 ease-in-out">
				<div class="bg-info/20 rounded-lg p-2">
					<NuxtImg
						src="/onlyplane.png"
						alt="LoungeGet logo"
						class="size-6" />
				</div>
				<span class="text-2xl font-bold text-foreground">
					LoungeGet
				</span>
			</NuxtLink>

			<!-- Error Code -->
			<h1 class="text-9xl font-extrabold text-info mb-4">
				404
			</h1>

			<!-- Message -->
			<h2
				class="text-2xl font-semibold text-foreground mb-3">
				Page not found
			</h2>

			<p class="text-muted-foreground mb-8">
				The page you’re looking for doesn’t exist or may
				have been moved.
			</p>

			<!-- Actions -->
			<div
				class="flex flex-col sm:flex-row gap-4 justify-center">
				<UButton
					label="Back To Home"
					variant="subtle"
					color="info"
					href="/"
					size="xl"
					class="text-3xl w-full block focus-visible:outline-none focus-visible:ring-2 focus-visible:bg-info/20 dark:focus-visible:bg-info/30 dark:focus-visible:text-gray-100 transition-all duration-200 ease-in-out"
					aria-label="Eroor 404! Back To Home" />
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
import { useError } from "#app";

const error = useError();

// Optional: handle only 404 specifically
if (error.value?.statusCode !== 404) {
	// You could customize messaging here later
}
</script>
