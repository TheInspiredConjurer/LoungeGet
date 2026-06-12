<template>
	<div class="pt-16 md:pt-24 pb-2">
		<div class="container px-4 sm:px-6 lg:px-14 mx-auto">
			<h2
				class="text-center text-4xl md:text-5xl lg:text-6xl font-bold text-foreground leading-tight">
				In a Hurry? search reviews instantly
			</h2>
		</div>
		<div class="container px-4 sm:px-6 lg:px-14 mx-auto">
			<!-- Search form -->
			<section
				class="container mx-auto bg-background/95 backdrop-blur-sm pt-4 mt-8">
				<!-- Need to integrate zod for TS-first schema validation -->
				<UForm
					class="my-4 flex flex-col gap-4 items-center">
					<UFormField
						name="searchText"
						:ui="{ root: 'min-w-full' }">
						<UInput
							icon="i-lucide-search"
							size="xl"
							variant="subtle"
							color="info"
							placeholder="Search airport/lounge"
							class="min-w-full"
							:ui="{
								base: 'text-center xl:text-start',
							}" />
					</UFormField>
					<div
						class="w-full grid grid-cols-1 lg:grid-cols-5 gap-5 lg:gap-3">
						<UFormField name="ratingdropdown">
							<USelect
								:ui="{
									base: 'w-full lg:min-w-fit',
									item: 'data-[state=checked]:bg-blue-100 dark:data-[state=checked]:bg-blue-500',
									itemLabel:
										'group-data-[state=checked]:text-info! font-medium',
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
									leadingIcon: 'text-info',
									itemLeadingIcon:
										'text-amber-300 group-hover:text-blue-100! group-data-[state=checked]:text-info!',
								}"
								v-model="selectRating"
								:items="ratingsDropdown"
								:icon="icon"
								size="xl"
								color="info" />
						</UFormField>

						<UFormField name="airports">
							<USelect
								:ui="{
									base: 'w-full lg:min-w-fit',
									item: 'data-[state=checked]:bg-blue-100 dark:data-[state=checked]:bg-blue-500',
									itemLabel:
										'group-data-[state=checked]:text-info! font-medium',
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
									leadingIcon: 'text-info',
									itemLeadingIcon:
										'text-amber-300 group-hover:text-blue-100! group-data-[state=checked]:text-info!',
								}"
								v-model="selectAirport"
								:items="airports"
								size="xl"
								color="info" />
						</UFormField>

						<UFormField name="lounges">
							<USelect
								:ui="{
									base: 'w-full lg:min-w-fit',
									item: 'data-[state=checked]:bg-blue-100 dark:data-[state=checked]:bg-blue-500',
									itemLabel:
										'group-data-[state=checked]:text-info! font-medium',
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
									leadingIcon: 'text-info',
									itemLeadingIcon:
										'text-amber-300 group-hover:text-blue-100! group-data-[state=checked]:text-info!',
								}"
								v-model="selectLounge"
								:items="lounges"
								size="xl"
								color="info" />
						</UFormField>

						<UFormField name="amenities">
							<USelectMenu
								:ui="{
									base: 'w-full lg:min-w-38',
									item: 'data-[state=checked]:bg-blue-100 dark:data-[state=checked]:bg-blue-500',
									itemLabel:
										'group-data-[state=checked]:text-info! font-medium',
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
									leadingIcon: 'text-info',
									itemLeadingIcon:
										'text-amber-300 group-hover:text-blue-100! group-data-[state=checked]:text-info!',
								}"
								v-model="selectedAmenities"
								multiple
								:items="amenities"
								placeholder="select amenity"
								size="xl"
								color="info" />
						</UFormField>

						<UFormField name="sortorder">
							<USelectMenu
								:ui="{
									base: 'w-full lg:min-w-40',
									item: 'data-[state=checked]:bg-blue-100 dark:data-[state=checked]:bg-blue-500',
									itemLabel:
										'group-data-[state=checked]:text-info! font-medium',
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
									leadingIcon: 'text-info',
									itemLeadingIcon:
										'text-amber-300 group-hover:text-blue-100! group-data-[state=checked]:text-info!',
								}"
								v-model="selectedSortOrder"
								:items="sortOrder"
								placeholder="sortBy"
								size="xl"
								color="info" />
						</UFormField>
					</div>
					<UButton
						label="Search"
						color="info"
						variant="subtle"
						size="xl"
						icon="streamline:magnifying-glass-circle"
						:ui="{ base: 'justify-center cursor-pointer focus-visible:bg-info/30 hover:bg-info/50', label: 'dark:text-white', }" />
				</UForm>
			</section>
			<section
				class="container mx-auto bg-background/95 backdrop-blur-sm pt-4 mt-8">
				<div v-if="reviewResults">Search results here</div>
			</section>
		</div>
	</div>
</template>

<script setup lang="ts">
import type { SelectItem, SelectMenuItem } from "@nuxt/ui";

const reviewResults: number = 0;

const ratingsDropdown = ref([
	{
		label: "All Ratings",
		value: null,
		icon: null,
	},
	{
		label: "4+ stars",
		value: "4 - 5",
		icon: "material-symbols:kid-star-sharp",
	},
	{
		label: "3 - 4 stars",
		value: "3 - 4",
		icon: "material-symbols:kid-star-sharp",
	},
	{
		label: "2 - 3 stars",
		value: "2 - 3",
		icon: "material-symbols:kid-star-sharp",
	},
	{
		label: "< 2 stars",
		value: "1 - 2",
		icon: "material-symbols:kid-star-sharp",
	},
] satisfies SelectItem[]);

const selectRating = ref(ratingsDropdown.value[0]?.value);

const icon = computed(
	() =>
		ratingsDropdown.value.find(
			(rating) => rating.value === selectRating.value
		)?.icon
);

// fetch airport data then show it in dropdown
const airports = ref([
	{
		label: "Select airport",
		value: null,
	},
	{
		label: "(LAX)",
		value: 1,
	},
	{
		label: "(JFK)",
		value: 2,
	},
	{ label: "(LHR)", value: 3 },
] satisfies SelectItem[]);

const selectAirport = ref(airports.value[0]?.value);

const lounges = ref([
	{
		label: "Select lounge",
		value: null,
	},
	{
		label: "Premium Lounge",
		value: 1,
	},
	{
		label: "Deluxe Lounge",
		value: 2,
	},
	{ label: "Diamond Lounge", value: 3 },
]);

const selectLounge = ref(lounges.value[0]?.value);

const amenities = ref<SelectMenuItem[]>([
	{
		label: "Wi-Fi",
		type: "item",
		value: "wifi",
	},
	{
		label: "Food",
		type: "item",
		value: "food",
	},
	{ label: "Shower", type: "item", value: "shower" },
	{ label: "Spa", type: "item", value: "spa" },
]);
const selectedAmenities = ref<SelectMenuItem[]>([]);

const sortOrder = ref<SelectMenuItem[]>([
	{
		label: "Name (A - Z)",
		type: "item",
		value: "name",
	},
	{
		label: "Name (Z - A)",
		type: "item",
		value: "-name",
	},
	{
		label: "Ratings (Low - High)",
		type: "item",
		value: "rating",
	},
	{
		label: "Ratings (High - Low)",
		type: "item",
		value: "-rating",
	},
]);
const selectedSortOrder = ref<SelectMenuItem[]>([]);
</script>

<style scoped></style>
