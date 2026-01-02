<template>
	<div
		class="relative bg-linear-to-br from-info/30 via-background to-primary/20 py-16 md:py-24 pb-2">
		<div class="container px-4 sm:px-6 lg:px-14 mx-auto">
			<div class="grid md:grid-cols-2 gap-12 items-center">
				<div class="space-y-6">
					<h1
						class="text-4xl md:text-5xl lg:text-6xl font-bold text-foreground leading-tight">
						Real Experiences from
						<span class="text-info">Real Travelers</span>
					</h1>
					<p class="text-lg text-muted-foreground max-w-lg text-wrap">
						Discover what passengers loved — and what they
						didn't — about lounges worldwide.
					</p>
					<div class="flex flex-wrap gap-4">
						<UButton
							label="Write a Review"
							icon="lucide:pen-line"
							color="info"
							variant="solid"
							size="xl"
							to="#"
							target="_blank"
							aria-label="Write a Review"
							class="gap-2 p-4 rounded-xl" />
						<UButton
							label="Browse Top Reviews"
							trailing-icon="material-symbols:arrow-right-alt"
							color="neutral"
							variant="subtle"
							size="xl"
							to="#"
							target="_blank"
							aria-label="Browse Top Reviews"
							class="gap-2 p-4 rounded-xl" />
					</div>
				</div>

				<!-- Right Side - Stats -->
				<div class="flex flex-col gap-4 md:items-end">
					<ReviewStats />
				</div>
			</div>

			
		</div>
	</div>
</template>

<script setup lang="ts">

</script>

<style scoped></style>
