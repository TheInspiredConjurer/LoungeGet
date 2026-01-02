<template>
		<div class="bg-muted/30 py-10">
			<div
				class="container mx-auto justify-items-center grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4 text-center">
				<div v-for="(value, index) in businessStats">
					<CircleProgress
						:value="value.value"
						:max="value.max"
						:label="value.label"
						color="#3B82F6"
						:size="value.size"
						:plus-icon="value.plusIcon" />
				</div>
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
const businessStats: Array<BusinessStatsType> = [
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
