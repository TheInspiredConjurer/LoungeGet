<template>
	<div
		class="space-y-6 mt-20 lg:mt-0 w-full lg:w-3/10 lg:ml-auto">
		<!-- Review Summary Widget -->
		<div class="bg-gray-100 dark:bg-gray-300">
			<div
				class="border border-default shadow-lg ring-default p-4">
				<h3
					class="text-center lg:text-start font-semibold dark:text-black">
					Review Summary
				</h3>
				<p
					class="text-center lg:text-start text-xs dark:text-gray-800 mt-6">
					Based on last 30 days
				</p>
				<div class="space-y-3 my-6 lg:my-8">
					<UCard
						:ui="{
							root: 'border-0! divide-none ring-0',
							body: 'p-0 sm:p-0 sm:py-6',
						}">
						<template #default>
							<div
								class="flex flex-col mt-2 mb-5 sm:mb-3 mx-6 gap-10">
								<div class="flex flex-col gap-10">
									<template
										v-for="(
											score, key
										) in reviewSummary.scores"
										:key="key">
										<div class="flex flex-col">
											<div class="flex justify-between">
												<h5
													class="capitalize text-sm font-semibold dark:text-gray-200">
													{{ score.label }}
												</h5>
												<h5
													class="font-semibold dark:text-gray-200">
													{{ score.value }}%
												</h5>
											</div>
											<UProgress
												color="info"
												:ui="{ indicator: score.color }"
												v-model="score.value" />
										</div>
									</template>
								</div>
							</div>
						</template>
					</UCard>
				</div>
			</div>
		</div>

		<!-- Most Mentioned Amenities -->
		<div class="bg-gray-100 dark:bg-gray-300">
			<div
				class="border border-default shadow-lg ring-default p-4">
				<h3
					class="text-center lg:text-start font-semibold dark:text-black">
					Most Mentioned Amenities
				</h3>

				<div class="space-y-3 my-6 lg:my-8">
					<UCard
						:ui="{
							root: 'border-0! divide-none ring-0',
							body: 'p-0 sm:p-0 sm:py-6',
						}">
						<template #default>
							<div
								class="flex flex-col mt-2 mb-5 sm:mb-3 mx-6 gap-10">
								<div class="flex flex-col gap-10">
									<template
										v-for="(
											amenity, index
										) in mostMentionedAmenties"
										:key="index">
										<div class="flex flex-col">
											<div class="flex justify-between">
												<h5
													class="capitalize text-sm font-semibold text-gray-700 dark:text-gray-200">
													{{ amenity.name }}
												</h5>
												<h5
													class="font-semibold dark:text-gray-200">
													{{ amenity.value }}%
												</h5>
											</div>
											<UProgress
												color="info"
												v-model="amenity.value" />
										</div>
									</template>
								</div>
							</div>
						</template>
					</UCard>
				</div>
			</div>
		</div>

		<!-- Lounge of the Week -->
		<div
			class="bg-linear-to-br from-info/10 to-info/5 border-info/20">
			<div class="p-6 space-y-4 flex flex-col">
				<UBadge
					class="w-fit self-center lg:self-start bg-info/20 text-info hover:bg-primary/30 font-bold rounded-full"
					>Lounge of the Week</UBadge
				>
				<div
					class="aspect-video rounded-lg bg-muted overflow-hidden">
					<NuxtImg
						src="https://images.unsplash.com/photo-1540541338287-41700207dee6?w=400&q=80"
						alt="Lounge of the week"
						class="w-full h-full object-cover" />
				</div>
				<div>
					<h3
						class="text-center lg:text-start font-semibold text-foreground">
						Turkish Airlines CIP Lounge
					</h3>
					<div
						class="flex justify-center lg:justify-start items-center gap-1 text-amber-500 mt-1">
						<UIcon
							name="i-heroicons-star-20-solid"
							class="size-4 fill-current" />
						<span class="font-medium pt-1">4.9</span>
					</div>
				</div>
				<div class="space-y-2">
					<p
						class="text-center lg:text-start text-sm font-medium text-foreground">
						Why people love it:
					</p>
					<ul
						class="text-sm text-muted-foreground space-y-1">
						<li class="text-center lg:text-start">
							• World-class dining options
						</li>
						<li class="text-center lg:text-start">
							• Cinema & golf simulator
						</li>
						<li class="text-center lg:text-start">
							• Luxurious spa services
						</li>
					</ul>
				</div>
				<UButton
					label="View Lounge"
					color="info"
					variant="solid"
					size="xl"
					to="#"
					target="_blank"
					aria-label="View Lounge"
					class="p-4 justify-center w-full" />
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type ReviewSummaryType = {
	scores: Array<{
		label: string;
		value: number;
		color: string;
	}>;
};

type MostMentionedAmenitiesType = {
	name: string;
	value: number;
};
const reviewSummary: Ref<ReviewSummaryType> = ref({
	scores: [
		{
			label: "Excellent",
			value: 65,
			color: "bg-green-500",
		},
		{ label: "Good", value: 22, color: "bg-blue-500" },
		{ label: "Average", value: 10, color: "bg-amber-500" },
		{ label: "Poor", value: 3, color: "bg-red-500" },
	],
});

const mostMentionedAmenties: Ref<
	Array<MostMentionedAmenitiesType>
> = ref([
	{ name: "High-Speed WiFi", value: 85 },
	{ name: "Food Quality", value: 78 },
	{ name: "Quiet Zones", value: 62 },
	{ name: "Shower Facilities", value: 54 },
]);
</script>

<style scoped></style>
