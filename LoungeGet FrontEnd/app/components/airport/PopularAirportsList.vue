<template>
	<ClientOnly>
	<div
		class="pt-6 flex flex-wrap items-center justify-center gap-6">
		<span class="text-sm text-gray-200"
			>Popular airports:</span
		>
		<template v-for="(value, index) in popularAirports">
			<UButton
				color="info"
				variant="solid"
				size="xl"
				class="cursor-pointer bg-info/20 text-black dark:text-gray-100 hover:bg-info hover:text-white transition-colors"
				:href="value.href">
				{{ value.code }} - {{ value.name }}
			</UButton>
		</template>
	</div>
	</ClientOnly>
</template>

<script setup lang="ts">
type PopularAirportsList = {
	code: string;
	name: string;
	href: string;
};

const popularAirports: Array<PopularAirportsList> = [
	{
		code: "JFK",
		name: "New York",
		href: "#",
	},
	{ code: "LHR", name: "London", href: "#" },
	{ code: "DXB", name: "Dubai", href: "#" },
	{
		code: "SIN",
		name: "Singapore",
		href: "#"
	},
	{
		code: "HKG",
		name: "Hong Kong",
		href: "#",
	},
];
</script>

<style scoped></style>
