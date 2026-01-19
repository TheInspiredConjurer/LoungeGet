<template>
	<section class="py-20 md:py-28">
		<div class="container mx-auto px-6 sm:px-0">
			<h2
				class="text-3xl md:text-4xl font-bold text-center mb-12">
				Why We Built LoungeGet
			</h2>
			<div
				class="grid lg:grid-cols-3 gap-6 max-w-352 mx-auto">
				<template
					v-for="(card, index) in whyCards"
					:key="index">
					<UCard
						:ui="{
							root: 'text-center mx-3 xl:mx-0 py-6',
							header: 'border-b-0 pb-0',
							body: 'border-b-0',
						}">
						<template #header>
							<div class="flex justify-center items-center">
								<div
									:class="card.color"
									class="inline-flex items-center justify-center rounded-full size-20 bg-muted mb-6">
									<UIcon
										:name="card.icon"
										class="size-14" />
								</div>
							</div>
						</template>
						<template #default>
							<h3 class="text-xl font-semibold mb-4">
								{{ card.title }}
							</h3>
							<p class="text-muted-foreground">
								{{ card.description }}
							</p>
						</template>
					</UCard>
				</template>
			</div>
		</div>
	</section>
</template>

<script setup lang="ts">
type WhyCardsType = {
	icon: string;
	title: string;
	description: string;
	color: string;
};

const whyCards: WhyCardsType[] = [
	{
		icon: "lucide:triangle-alert",
		title: "The Problem",
		description:
			"Airport lounges are scattered across different providers, access rules are confusing, and reliable information is hard to find.",
		color: "text-orange-500",
	},
	{
		icon: "mdi:lightbulb-on-10",
		title: "Our Solution",
		description:
			"A single platform to browse lounges, compare amenities, read trusted reviews, and find the best places to relax — anywhere in the world.",
		color: "text-info",
	},
	{
		icon: "material-symbols:favorite-outline",
		title: "The Impact",
		description:
			"Less stress. Better decisions. More enjoyable journeys.",
		color: "text-green-500",
	},
];
</script>

<style scoped></style>
