<template>
	<div
		class="relative bg-linear-to-br from-info/30 via-background to-gray-500/20 dark:from-info/30 dark:via-background dark:to-blue-200/30 py-16 md:py-24 pb-2">
		<div class="container px-4 sm:px-6 lg:px-14 mx-auto">
			<div class="grid md:grid-cols-2 gap-12 items-center">
				<div class="space-y-6">
					<h1
						class="text-center md:text-left text-4xl md:text-5xl lg:text-6xl font-bold text-foreground leading-tight">
						Real Experiences from
						<span class="text-info">Real Travelers</span>
					</h1>
					<p
						class="text-center md:text-left text-lg text-muted-foreground max-w-lg text-wrap pe-8 sm:pe-0">
						Discover what passengers loved — and what they
						didn't — about lounges worldwide.
					</p>
					<div class="flex flex-col xl:flex-row gap-4 pe-0">
						<UButton
							label="Write a Review"
							icon="lucide:pen-line"
							color="info"
							variant="solid"
							size="xl"
							to="#"
							target="_blank"
							aria-label="Write a Review"
							class="gap-2 p-4 rounded-xl justify-center dark:text-white dark:focus-visible:outline-2 dark:focus-visible:outline-info dark:focus-visible:outline-offset-2  transition-all duration-200 ease-in-out" />
						<UButton
							label="Browse Top Reviews"
							trailing-icon="material-symbols:arrow-right-alt"
							color="neutral"
							variant="subtle"
							size="xl"
							to="#"
							target="_blank"
							aria-label="Browse Top Reviews"
							class="gap-2 p-4 rounded-xl justify-center focus-visible:ring-info!" />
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

<script setup lang="ts"></script>

<style scoped></style>
