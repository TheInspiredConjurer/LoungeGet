<template>
	<div class="py-16 md:py-24">
		<div class="container mx-auto">
			<div class="text-center mb-12">
				<h2
					class="text-3xl md:text-4xl font-bold text-foreground mb-4">
					Amenities by Category
				</h2>
				<p class="text-muted-foreground max-w-2xl mx-auto">
					From relaxation to productivity, discover what
					premium lounges have to offer
				</p>
			</div>

			<div
				class="mx-4 md:mx-2 lg:mx-4 xl:mx-14 grid md:grid-cols-2 gap-8">
				<AmenityCategoriesCard
					v-for="item in amenityCategories"
					:key="item.title"
					:title="item.title"
					:description="item.description"
					:icon="item.icon"
					:color="item.color"
					:amenities="item.amenities" />
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const amenityCategories = [
	{
		title: "Relaxation",
		description: "Unwind before your flight",
		icon: "material-symbols:bed",
		color: "from-purple-500 to-indigo-600",
		amenities: [
			{
				name: "Sleeping Pods",
				icon: "material-symbols:bed",
			},
			{
				name: "Spa Services",
				icon: "material-symbols:spa-rounded",
			},
			{
				name: "Massage Chairs",
				icon: "solar:armchair-2-outline",
			},
		],
	},
	{
		title: "Productivity",
		description: "Stay connected and get work done",
		icon: "mdi:briefcase-arrow-left-right",
		color: "from-blue-500 to-cyan-600",
		amenities: [
			{
				name: "Private Meeting Rooms",
				icon: "streamline-ultimate:multiple-users-1-bold",
			},
			{ name: "High-Speed Wi-Fi", icon: "typcn:wi-fi" },
			{
				name: "Printing Services",
				icon: "mdi:printer-outline",
			},
		],
	},
	{
		title: "Dining",
		description: "Savor premium cuisine",
		icon: "uil:utensils-alt",
		color: "from-amber-500 to-orange-600",
		amenities: [
			{
				name: "Buffet Dining",
				icon: "lucide:utensils-crossed",
			},
			{
				name: "À La Carte Menu",
				icon: "line-md:coffee-filled-loop",
			},
			{
				name: "Premium Bar",
				icon: "material-symbols:wine-bar",
			},
		],
	},
	{
		title: "Refresh",
		description: "Freshen up for your journey",
		icon: "tabler:droplets-filled",
		color: "from-teal-500 to-emerald-600",
		amenities: [
			{ name: "Showers", icon: "tabler:droplets-filled" },
			{
				name: "Changing Rooms",
				icon: "streamline-ultimate:multiple-users-1-bold",
			},
			{
				name: "Towel Service",
				icon: "material-symbols:spa-rounded",
			},
		],
	},
];
</script>

<style scoped></style>
