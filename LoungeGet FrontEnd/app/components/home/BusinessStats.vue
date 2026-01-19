<template>
	<div
		class="container mx-auto bg-muted/30 dark:bg-default py-10 space-y-4">
		<h2
			class="text-center lg:text-start text-3xl md:text-4xl font-bold text-foreground px-4 sm:px-6 lg:px-14 mb-12">
			Business Stats
		</h2>
		<div
			class="container mx-auto justify-items-center grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-30 xl:gap-2 sm:px-10 md:px-0 text-center">
			<ClientOnly fallback="loading business stats...">
				<div v-for="(value, index) in businessStats" :key="index">
					<HomeCircleProgress
						:value="value.value"
						:max="value.max"
						:label="value.label"
						color="#3B82F6"
						:size="value.size"
						:plus-icon="value.plusIcon" />
				</div>
			</ClientOnly>
		</div>
	</div>
</template>

<script setup lang="ts">
type BusinessStatsType = {
	index: number;
	value: number;
	max: number;
	label: string;
	size: number;
	plusIcon: boolean;
};
const businessStats: BusinessStatsType[] = [
	{
		index: 1,
		value: 800,
		max: 1000,
		label: "Customers Registered",
		size: 300,
		plusIcon: true,
	},
	{
		index: 2,
		value: 500,
		max: 560,
		label: "Airports",
		size: 300,
		plusIcon: false,
	},
	{
		index: 1,
		value: 700,
		max: 1000,
		label: "Customers Registered",
		size: 300,
		plusIcon: false,
	},
	{
		index: 1,
		value: 790,
		max: 1000,
		label: "Customers Registered",
		size: 300,
		plusIcon: true,
	},
];
</script>

<style scoped></style>
