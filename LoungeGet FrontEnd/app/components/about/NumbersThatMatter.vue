<template>
	<div
		class="py-20 md:py-28 bg-linear-to-br from-info/10 via-transparent to-accent/10">
		<div class="container mx-auto px-6 lg:px-0">
			<h2
				class="text-3xl md:text-4xl font-bold text-center mb-12">
				Numbers That Matter
			</h2>
			<div
				class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-20 md:gap-12 lg:gap-8 max-w-4xl mx-auto">
				<template
					v-for="(stat, index) in stats"
					:key="index">
					<div class="text-center">
						<div
							class="text-4xl md:text-5xl font-bold bg-gradient-primary bg-clip-text text-transparent mb-2">
							{{ stat.value }}
						</div>
						<p class="text-muted-foreground font-medium">
							{{ stat.label }}
						</p>
					</div>
				</template>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type StatsType = { value: string; label: string };

const stats: StatsType[] = [
	{ value: "180+", label: "Airports Covered" },
	{ value: "1,200+", label: "Lounges Listed" },
	{ value: "12,000+", label: "Reviews" },
	{ value: "30,000+", label: "Monthly Travelers" },
];
</script>

<style scoped></style>
