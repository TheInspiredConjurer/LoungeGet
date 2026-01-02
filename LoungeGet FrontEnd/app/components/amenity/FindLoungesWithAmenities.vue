<template>
	<div class="py-16 md:py-24">
		<div class="container mx-auto">
			<div class="text-center mb-12">
				<h2
					class="text-3xl md:text-4xl font-bold text-foreground mb-4">
					Find Lounges with...
				</h2>
				<p class="text-muted-foreground max-w-2xl mx-auto">
					Looking for specific amenities? We've got you
					covered.
				</p>
			</div>

			<div class="grid grid-cols-1 xl:grid-cols-3 gap-6">
				<UCard
					v-for="(card, index) in conversionHooks"
					:ui="{ root: 'text-center', header: 'border-b-0', body: 'border-b-0' }">
					<template #header>
						<h3
							class="text-xl font-bold text-foreground mb-2">
							{{ card.question }}
						</h3>
					</template>

					<template #default>
						<p class="text-muted-foreground text-sm mb-6">
							{{ card.description }}
						</p>
					</template>

					<template #footer>
						<UButton
							variant="subtle"
							color="info"
							trailing-icon="i-lucide-arrow-right"
							href="#"
							size="xl"
							class="w-full justify-center">
							{{ card.buttonText }}
						</UButton>
					</template>
				</UCard>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type conversionHookType = {
	question: string;
	description: string;
	buttonText: string;
	filter: string;
};

const conversionHooks: conversionHookType[] = [
	{
		question: "Looking for a shower?",
		description:
			"Freshen up between flights with premium shower facilities",
		buttonText: "View Lounges with Showers",
		filter: "showers",
	},
	{
		question: "Need to work?",
		description:
			"Stay productive with high-speed Wi-Fi and meeting rooms",
		buttonText: "View Business-Ready Lounges",
		filter: "wifi",
	},
	{
		question: "Want to relax?",
		description:
			"Unwind in comfort with sleeping pods and spa services",
		buttonText: "View Lounges with Sleep Pods",
		filter: "sleep",
	},
];
</script>

<style scoped></style>
