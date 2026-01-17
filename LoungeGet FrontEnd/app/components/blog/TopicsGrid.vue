<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<h2 class="mb-8 font-bold text-2xl text-center lg:text-start">
			Explore By Topic
		</h2>
		<UPageGrid>
			<UPageCard
				v-for="(topic, index) in topics"
				:key="index"
				v-bind="topic"
				:to="topic.link"
				variant="outline"
				:ui="{
					wrapper: 'items-center',
					root: 'group hover:-translate-y-2 hover:shadow-lg hover:shadow-info-100 has-focus-visible:ring-info has-focus-visible:bg-info/5 dark:has-focus-visible:bg-gray-800 dark:has-focus-visible:shadow-lg dark:has-focus-visible:shadow-info has-focus-visible:shadow-lg has-focus-visible:-translate-y-2 transition-all duration-200',
					header: 'mb-0',
					leading: `p-4 rounded-xl ${topic.color}`,
					leadingIcon: `size-9 ${topic.iconColor}`,
				}">
				<template #body>
					<h3
						class="font-semibold group-hover:text-info dark:group-hover:text-info-400 group-focus-within:text-blue-600 dark:group-focus-within:text-blue-300 transition-colors">
						{{ topic.name }}
					</h3>
				</template>
			</UPageCard>
		</UPageGrid>
	</div>
</template>

<script setup lang="ts">
type TopicsType = {
	name: String;
	icon: String;
	color: String;
	iconColor: string;
	link: string;
};

const topics: Array<TopicsType> = [
	{
		name: "Airport Guides",
		icon: "i-heroicons-map-pin",
		color: "bg-blue-500/10",
		iconColor: "text-blue-600",
		link: "#",
	},
	{
		name: "Lounge Reviews",
		icon: "material-symbols:star-outline",
		color: "bg-amber-500/10",
		iconColor: "text-amber-600",
		link: "#",
	},
	{
		name: "Travel Tips",
		icon: "mdi:lightbulb-on-10",
		color: "bg-green-500/10",
		iconColor: "text-green-600",
		link: "#",
	},
	{
		name: "Business Travel",
		icon: "mdi:briefcase-arrow-left-right",
		color: "bg-purple-500/10",
		iconColor: "text-purple-600",
		link: "#",
	},
	{
		name: "Food & Dining",
		icon: "uil:utensils-alt",
		color: "bg-red-500/10",
		iconColor: "text-red-600",
		link: "#",
	},
	{
		name: "City Spotlights",
		icon: "solar:buildings-2-outline",
		color: "bg-cyan-500/10",
		iconColor: "text-cyan-600",
		link: "#",
	},
	{
		name: "Layover Hacks",
		icon: "material-symbols:av-timer",
		color: "bg-orange-500/10",
		iconColor: "text-orange-600",
		link: "#",
	},
	{
		name: "Industry News",
		icon: "lucide:newspaper",
		color: "bg-slate-500/10",
		iconColor: "text-slate-600",
		link: "#",
	},
];
</script>

<style scoped>

</style>
