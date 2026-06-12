<template>
	<div
		class="container px-4 sm:px-6 lg:px-14 mx-auto py-16 md:pt-24">
		<h2
			class="text-center lg:text-start text-2xl md:text-3xl font-bold text-foreground mb-8">
			Top Rated Lounges This Month
		</h2>
		<div>
			<UCarousel
				v-slot="{ item }"
				:items="topRatedLounges"
				arrows
				:ui="{
					root: 'max-w-full!',
					item: 'lg:basis-1/3',
					controls:
						'absolute -bottom-15 left-1/2 lg:bottom-[112%] lg:left-[96%]',
				}"
				class="w-full max-w-xs mx-auto">
				<UCard
					:ui="{
						root: 'divide-none overflow-auto ring-none border-0! bg-gray-100 dark:bg-gray-300 ring-0 min-h-95',
						header: '',
						body: 'p-0 sm:p-0 border-b-fuchsia-300',
					}">
					<template #header>
						<div
							class="flex w-full justify-between items-start">
							<div class="flex flex-col gap-1">
								<h2 class="font-bold dark:text-gray-800">
									{{ item.name }}
								</h2>
								<h2
									class="text-gray-400 dark:text-gray-600">
									{{ item.airport }}
								</h2>
							</div>
							<UBadge
								variant="solid"
								color="info"
								size="xl"
								class="flex items-center gap-1 font-bold rounded-full bg-amber-100">
								<UIcon
									name="i-heroicons-star-20-solid"
									class="size-5 text-amber-500 dark:text-amber-600" />
								<h2
									class="font-bold inline-flex text-amber-500 dark:text-amber-600">
									{{ item.rating.toPrecision(2) }}
								</h2>
							</UBadge>
						</div>
					</template>

					<template #default>
						<div class="flex flex-col mt-2 mx-6 gap-10">
							<div
								v-for="(value, key) in item.scores"
								:key="key"
								class="flex flex-col gap-1">
								<div class="flex justify-between">
									<h5
										class="capitalize text-sm font-semibold text-gray-700">
										{{ key }}
									</h5>
									<h5
										class="font-semibold dark:text-gray-600">
										{{ value }}%
									</h5>
								</div>
								<UProgress
									color="info"
									v-model="item.scores[key]" />
							</div>
						</div>
					</template>
					<template #footer>
						<UButton
							to="#"
							target="_blank"
							color="info"
							variant="outline"
							size="xl"
							class="w-full justify-center dark:text-blue-600 dark:hover:text-white dark:hover:bg-info dark:focus:bg-info/70 dark:focus:text-white focus:bg-info/20"
							:title="`View Top Rated Reviews of ${item.airport}`"
							>View Reviews</UButton
						>
					</template>
				</UCard>
			</UCarousel>
		</div>
	</div>
</template>

<script setup lang="ts">
type TopRatedLoungesType = {
	id: number;
	name: string;
	airport: string;
	rating: number;
	scores: {
		cleanliness: number;
		comfort: number;
		food: number;
		staff: number;
	};
};

const topRatedLounges: Ref<TopRatedLoungesType[]> = ref([
	{
		id: 1,
		name: "Emirates First Class Lounge",
		airport: "Dubai International",
		rating: 4.9,
		scores: {
			cleanliness: 98,
			comfort: 95,
			food: 97,
			staff: 96,
		},
	},
	{
		id: 2,
		name: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		rating: 4.8,
		scores: {
			cleanliness: 96,
			comfort: 94,
			food: 95,
			staff: 97,
		},
	},
	{
		id: 3,
		name: "Singapore Airlines SilverKris",
		airport: "Changi Airport",
		rating: 4.8,
		scores: {
			cleanliness: 97,
			comfort: 96,
			food: 94,
			staff: 95,
		},
	},
]);
</script>

<style scoped></style>
