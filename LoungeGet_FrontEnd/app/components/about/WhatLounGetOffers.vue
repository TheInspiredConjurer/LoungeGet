<template>
	<div class="py-20 md:py-28">
		<div class="container mx-auto px-6 sm:px-0">
			<h2
				class="text-3xl md:text-4xl font-bold text-center mb-12">
				What LoungeGet Offers
			</h2>
			<div
				class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 max-w-5xl mx-auto">
				<template
					v-for="(feature, index) in features"
					:key="index">
					<UCard
						:ui="{
							root: 'group hover:shadow-lg transition-shadow',
							header: 'border-b-0 pb-0',
							body: 'border-b-0 p-6',
						}">
						<template #default>
							<div
								class="flex items-center lg:items-start gap-4">
								<div
									class="shrink-0 size-12 rounded-lg bg-radial from-info from-40% to-info/20 to-90% flex items-center justify-center">
									<UIcon
										:name="feature.icon"
										class="size-6 text-white" />
								</div>
								<div>
									<h3 class="font-semibold mb-2">
										{{ feature.title }}
									</h3>
									<p class="text-sm text-muted-foreground">
										{{ feature.description }}
									</p>
								</div>
							</div>
						</template>
					</UCard>
				</template>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type FeaturesType = {
	icon: string;
	title: string;
	description: string;
};

const features: FeaturesType[] = [
	{
		icon: "i-heroicons-map-pin",
		title: "Explore Airports",
		description:
			"Find lounges across hundreds of airports.",
	},
	{
		icon: "solar:buildings-2-outline",
		title: "Compare Lounges",
		description:
			"See facilities, comfort levels, and access options.",
	},
	{
		icon: "tabler:sparkles",
		title: "Discover Amenities",
		description:
			"From showers to sleeping pods to fast Wi-Fi.",
	},
	{
		icon: "material-symbols:chat-bubble-outline",
		title: "Read Trusted Reviews",
		description: "Learn from real traveler experiences.",
	},
	{
		icon: "mdi:book-open-blank-variant-outline",
		title: "Stay Updated",
		description:
			"Travel tips, guides, and industry insights in our blog.",
	},
];
</script>

<style scoped></style>
