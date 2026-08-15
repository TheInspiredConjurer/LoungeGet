<template>
	<div class="container px-4 sm:px-6 lg:px-14 mx-auto">
		<!-- Search form -->
		<section
			class="container mx-auto bg-background/95 backdrop-blur-sm pt-4 mt-8">
			<!-- Need to integrate zod for TS-first schema validation -->
			<UForm class="my-4 flex flex-col gap-4 items-center">
				<UFormField
					name="searchText"
					:ui="{ root: 'min-w-full' }">
					<UInput
						icon="i-lucide-search"
						size="xl"
						variant="subtle"
						color="info"
						placeholder="Search airport by name, ICAO code or IATA Code"
						class="min-w-full"
						:ui="{ base: 'text-center xl:text-start' }" />
				</UFormField>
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
							@update:open="onOpen"
							@update:modelValue="selectSubdivision">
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

					<UFormField name="timeZone">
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
							:items="timeZone"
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
					:ui="{
						base: 'justify-center cursor-pointer focus-visible:bg-info/30 hover:bg-info/50',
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
const selectedCountry: Ref<
	{ geoname_id: number; name: string } | undefined
> = ref(undefined);

const airportResults: number = 0;

const {
	data: countries,
	status:countryFetchStatus,
	execute,
} = await useAPI<{ geoname_id: number; name: string }[]>(
	"/reference/countries/",
	{ key: "all-countries", immediate: false },
);

function onOpen() {
	if (!countries.value?.length) {
		execute();
	}

}

async function selectSubdivision(selectedCountry: { geoname_id: number; name: string }) {
	console.log(selectedCountry.geoname_id);
	console.log("Fetching subdivisions");
	const {
		data: subdivisions,
		status:subdivisionFetchStatus,
		execute,
	}=await useAPI<{geoname_id: number; name: string}[]>(
		"/reference/subdivisions/",
		{key: "all-subdivisions", immediate: true},);
	console.log(subdivisions.value);
}


// fetch airport data then show it in dropdown
const airportype = ref([
	{ label: "Select airport type", value: null },
	{ label: "SMALL", value: "small_airport" },
	{ label: "MEDIUM", value: "medium_airport" },
	{ label: "LARGE", value: "large_airport" },
] satisfies SelectItem[]);

const selectAirportType = ref(airportype.value[0]?.value);

const timeZone = ref([
	{ label: "Select Time Zone", value: null },
	{ label: "UTC - 0", value: 1 },
	{ label: "UTC + 1", value: 2 },
	{ label: "UTC + 2", value: 3 },
]);

const selectLounge = ref(timeZone.value[0]?.value);

const amenities = ref<SelectMenuItem[]>([
	{ label: "Wi-Fi", type: "item", value: "wifi" },
	{ label: "Food", type: "item", value: "food" },
	{ label: "Shower", type: "item", value: "shower" },
	{ label: "Spa", type: "item", value: "spa" },
]);
const selectedAmenities = ref<SelectMenuItem[]>([]);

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
</script>

<style scoped></style>
