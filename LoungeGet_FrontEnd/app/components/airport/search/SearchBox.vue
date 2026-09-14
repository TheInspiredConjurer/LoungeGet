<template>
	<div class="container px-4 sm:px-6 lg:px-14 mx-auto">
		<!-- Search form -->
		<section
			class="container mx-auto bg-background/95 backdrop-blur-sm pt-4 mt-8">
			<!-- Need to integrate zod for TS-first schema validation -->
			<UForm class="my-4 flex flex-col gap-4 items-center">
				<UFormField
					name="searchText"
					:ui="{ root: 'min-w-full text-center' }">
					<UInput
						icon="i-lucide-search"
						size="xl"
						variant="subtle"
						color="info"
						placeholder="Search airport by name, ICAO code or IATA Code"
						class="min-w-full"
						v-model.trim="airportSearchText"
						:ui="{ base: 'text-center xl:text-start' }" />

					<UButton
						label="Search"
						color="info"
						variant="subtle"
						size="xl"
						icon="streamline:magnifying-glass-circle"
						@click="advancedAirportSearch"
						:ui="{
							base: 'mt-6 cursor-pointer focus-visible:bg-info/30 hover:bg-info/50',
							label: 'dark:text-white',
						}" />
				</UFormField>

				<!-- Divider -->
				<span class="my-10 flex w-full items-center">
					<span
						class="h-px flex-1 bg-linear-to-r from-transparent to-gray-300"></span>

					<span
						class="shrink-0 px-4 text-gray-900 dark:text-gray-300"
						>Or Search By Filters</span
					>

					<span
						class="h-px flex-1 bg-linear-to-l from-transparent to-gray-300"></span>
				</span>

				<div
					class="w-full grid grid-cols-1 lg:grid-cols-5 gap-5 lg:gap-3">
					<UFormField name="countryDropdown">
						<USelectMenu
							:items="countries"
							v-model="selectedCountry"
							:loading="countryFetchStatus === 'pending'"
							label-key="name"
							:search-input="{ icon: 'i-lucide-search' }"
							placeholder="Select country"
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
							color="info"
							size="xl"
							virtualize
							@update:open="onCountryDropdownOpen">
							<template #leading="{ modelValue, ui }">
								<UIcon
									name="i-lucide-earth"
									:class="ui.leadingIcon()" />
							</template>
						</USelectMenu>
					</UFormField>

					<UFormField
						name="subdivisionDropdown"
						v-if="selectedCountry">
						<USelectMenu
							:items="subdivisions"
							v-model="selectedSubdivision"
							:loading="
								subdivisionFetchStatus === 'pending'
							"
							virtualize
							label-key="name"
							:search-input="{ icon: 'i-lucide-search' }"
							placeholder="Select subdivision"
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
							color="info"
							size="xl"
							@update:open="onSubdivisionDropdownOpen">
							<template #leading="{ modelValue, ui }">
								<UIcon
									name="i-lucide-earth"
									:class="ui.leadingIcon()" />
							</template>
						</USelectMenu>
					</UFormField>

					<UFormField
						name="subdivisionDropdown"
						v-if="selectedSubdivision">
						<USelectMenu
							:items="cities"
							v-model="selectedCity"
							:loading="cityFetchStatus === 'pending'"
							virtualize
							label-key="name"
							:search-input="{ icon: 'i-lucide-search' }"
							placeholder="Select city"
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
							color="info"
							size="xl"
							@update:open="onCityDropdownOpen">
							<template #leading="{ modelValue, ui }">
								<UIcon
									name="i-lucide-earth"
									:class="ui.leadingIcon()" />
							</template>
						</USelectMenu>
					</UFormField>
					<UFormField name="airportype">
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
							v-model="selectAirportType"
							:items="airportype"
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
					@click="advancedAirportSearch"
					:ui="{
						base: 'mt-2 justify-center cursor-pointer focus-visible:bg-info/30 hover:bg-info/50',
						label: 'dark:text-white',
					}" />
			</UForm>
		</section>
		<section
			class="container mx-auto bg-background/95 backdrop-blur-sm pt-4 mt-8">
			<div v-if="airportResults">Search results here</div>
		</section>
	</div>
</template>

<script setup lang="ts">
import type { SelectItem, SelectMenuItem } from "@nuxt/ui";
const airportSearchText: Ref<string | null> = ref(null);
const selectedCountry: Ref<
	{ geoname_id: number; name: string } | undefined
> = ref(undefined);
const selectedSubdivision: Ref<
	{ geoname_id: number; name: string } | undefined
> = ref(undefined);
const selectedCity: Ref<
	{ geoname_id: number; name: string } | undefined
> = ref(undefined);

const router = useRouter();
const route = useRoute();

const airportResults: number = 0;

const {
	data: countries,
	status: countryFetchStatus,
	execute: countryFetchExecute,
} = await useAPI<{ geoname_id: number; name: string }[]>(
	"/reference/countries/",
	{ key: "all-countries", immediate: false },
);

function onCountryDropdownOpen() {
	if (!countries.value?.length) {
		countryFetchExecute();
	}
}

watch(selectedCountry, () => {
	subdivisionFetchExecute();
});

const computedSubdivisionURL: ComputedRef = computed(() => {
	return (
		`reference/subdivisions/` +
		selectedCountry.value?.geoname_id
	);
});

const {
	data: subdivisions,
	status: subdivisionFetchStatus,
	execute: subdivisionFetchExecute,
} = await useAPI<{ geoname_id: number; name: string }[]>(
	computedSubdivisionURL,
	{
		key: "all-subdivisions",
		immediate: false,
		server: false,
	},
);

function onSubdivisionDropdownOpen() {
	if (!subdivisions.value?.length) {
		subdivisionFetchExecute();
	}
}

watch(selectedSubdivision, () => {
	cityFetchExecute();
});

const computedCityURL: ComputedRef = computed(() => {
	return (
		`reference/cities/` +
		selectedSubdivision.value?.geoname_id
	);
});

const {
	data: cities,
	status: cityFetchStatus,
	execute: cityFetchExecute,
} = await useAPI<{ geoname_id: number; name: string }[]>(
	computedCityURL,
	{ key: "all-cities", immediate: false, server: false },
);

function onCityDropdownOpen() {
	if (!cities.value?.length) {
		cityFetchExecute();
	}
}

// fetch airport data then show it in dropdown
const airportype = ref([
	{ label: "Select airport type", value: null },
	{ label: "SMALL", value: "small_airport" },
	{ label: "MEDIUM", value: "medium_airport" },
	{ label: "LARGE", value: "large_airport" },
] satisfies SelectItem[]);

const selectAirportType = ref(airportype.value[0]?.value);

const sortOrder = ref<SelectMenuItem[]>([
	{ label: "Name (A - Z)", type: "item", value: "name" },
	{ label: "Name (Z - A)", type: "item", value: "-name" },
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

const advancedAirportSearch = async () => {
	let query = {};
	if (airportSearchText.value) {
		query = { ...query, q: airportSearchText.value };
	}
	await navigateTo({
		query: { ...route.query, q: airportSearchText.value },
	});
};
</script>

<style scoped></style>
