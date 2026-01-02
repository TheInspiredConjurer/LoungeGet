<template>
	<div class="py-16 md:py-24">
		<div class="container mx-auto">
			<div class="text-center mb-12">
				<h2
					class="text-3xl md:text-4xl font-bold text-foreground mb-4">
					Amenity Icons Guide
				</h2>
				<p class="text-muted-foreground max-w-2xl mx-auto">
					Learn to recognize these icons when browsing
					lounges
				</p>
			</div>

			<div
				class="flex flex-wrap justify-center gap-4 max-w-3xl mx-auto">
				<div
					class="flex items-center gap-2 py-2 select-none"
					v-for="(icon, index) in iconLegend"
					:key="index">
					<UBadge
						:label="icon.name"
						:icon="icon.icon"
						size="xl"
						variant="subtle"
						square
						:ui="{
							base: 'p-3 rounded-full bg-card dark:bg-blue-800',
							leadingIcon: 'text-info dark:text-white',
							label: 'text-info dark:text-white',
						}" />
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type iconLegendType = {
	icon: string;
	name: string;
};

const iconLegend: iconLegendType[] = [
	{
		icon: "material-symbols:android-wifi-4-bar",
		name: "Wi-Fi",
	},
	{
		icon: "material-symbols:coffee-sharp",
		name: "Coffee Bar",
	},
	{ icon: "lucide:droplets", name: "Showers" },
	{ icon: "mdi:bed", name: "Sleep Pods" },
	{ icon: "lucide:utensils-crossed", name: "Dining" },
	{
		icon: "material-symbols:wine-bar-rounded",
		name: "Bar",
	},
	{ icon: "material-symbols:print", name: "Printing" },
	{ icon: "tabler:users-group", name: "Meeting Rooms" },
	{ icon: "tabler:sparkles", name: "Spa" },
	{
		icon: "material-symbols:av-timer",
		name: "24/7 Access",
	},
];
</script>

<style scoped></style>
