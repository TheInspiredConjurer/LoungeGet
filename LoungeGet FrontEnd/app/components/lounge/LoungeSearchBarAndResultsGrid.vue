<template>
	<div
		class="container py-16 px-4 sm:px-6 lg:px-14 mx-auto">
		<section class="relative py-16 bg-gradient-hero">
			<div class="container">
				<div
					class="max-w-3xl mx-auto text-center space-y-4">
					<h1
						class="text-4xl md:text-5xl font-bold text-foreground">
						Browse Airport Lounges
					</h1>
					<p class="text-lg text-muted-foreground">
						Discover and compare premium airport lounges
						worldwide. Find the perfect retreat for your
						next journey.
					</p>
				</div>
			</div>
		</section>
		<ClientOnly fallback="loading searchbar...">
			<section
				class="py-8 border-b border-border/50 bg-card/50">
				<div class="container">
					<div class="flex flex-col gap-5">
						<div
							class="flex flex-col sm:flex-row w-full items-center justify-between gap-4">
							<div class="w-full sm:grow">
								<UInput
									v-model="SearchText"
									type="text"
									size="xl"
									placeholder="Search for lounges..."
									color="info"
									class="w-full" />
							</div>
							<div
								class="w-full sm:w-auto flex flex-col sm:flex-row gap-4">
								<UButton
									label="Search"
									color="info"
									variant="subtle"
									size="xl"
									icon="streamline:magnifying-glass-circle"
									:ui="{
										base: 'justify-center hover:bg-info/20 cursor-pointer focus-visible:bg-info/20 dark:hover:text-gray-100 dark:focus-visible:text-gray-100 transition-1ll duration-200 ease-in-out',
									}" />
								<UButton
									label="Advanced Search"
									color="info"
									variant="subtle"
									size="xl"
									icon="lucide:sliders-horizontal"
									:ui="{
										base: 'justify-center hover:bg-info/20 cursor-pointer focus-visible:bg-info/20 dark:hover:text-gray-100 dark:focus-visible:text-gray-100 transition-1ll duration-200 ease-in-out',
									}"
									@click="toggleAdvancedSearchModal" />
							</div>
						</div>

						<div>
							<UCollapsible
								:open="AdvancedSearchModalOpen"
								:unmount-on-hide="false">
								<template #content>
									<div
										class="w-full mx-auto mt-4 space-y-6 rounded-lg border border-info bg-card shadow-sm">
										<div
											class="p-4 border-b border-info bg-muted/50 rounded-t-lg">
											<h3 class="font-semibold text-info">
												Advanced Search Options
											</h3>
											<p
												class="text-sm text-muted-foreground">
												Refine your lounge search
											</p>
										</div>
										<div
											class="px-4 pt-8 pb-10 border-b border-info grid grid-cols-1 sm:grid-cols-[140px_1fr] justify-items-center sm:justify-items-start items-center gap-2 hover:bg-muted/30 transition-colors">
											<h3 class="font-semibold text-muted">
												Sort By
											</h3>
											<div>
												<USelect
													:items="sortingCriteria"
													value-key="value"
													color="info"
													class="w-48"
													placeholder="Select sort criteria" />
											</div>
										</div>
										<div
											class="px-4 pt-8 pb-10 border-b border-info grid grid-cols-1 sm:grid-cols-[140px_1fr] justify-items-center sm:justify-items-start items-center gap-2 hover:bg-muted/30 transition-colors">
											<h3 class="font-semibold text-muted">
												Amenities
											</h3>
											<div>
												<UCheckboxGroup
													v-model="checkedAmenityItem"
													:items="amenityItems"
													color="info"
													orientation="horizontal"
													:ui="{
														fieldset:
															'flex-col sm:flex-row sm:flex-wrap gap-9',
													}" />
											</div>
										</div>
										<div
											class="px-4 pt-8 pb-10 border-b border-info grid grid-cols-1 sm:grid-cols-[140px_1fr] justify-items-center sm:justify-items-start items-center gap-2 hover:bg-muted/30 transition-colors">
											<h3 class="font-semibold text-muted">
												Min Rating
											</h3>
											<div>
												<USelect
													:items="ratingCriteria"
													value-key="value"
													color="info"
													class="w-48"
													placeholder="Select rating" />
											</div>
										</div>
										<div
											class="px-4 pt-8 pb-10 border-b border-info grid grid-cols-1 sm:grid-cols-[140px_1fr] justify-items-center sm:justify-items-start items-center gap-2 hover:bg-muted/30 transition-colors">
											<h3 class="font-semibold text-muted">
												Hours
											</h3>
											<div>
												<USelect
													:items="openingHoursCriteria"
													value-key="value"
													color="info"
													class="w-64"
													placeholder="Select opening hours" />
											</div>
										</div>
										<div
											class="px-4 pt-8 pb-10 flex flex-col sm:flex-row justify-between items-center gap-6 hover:bg-muted/30 transition-colors">
											<UButton
												label="Reset All"
												color="warning"
												variant="subtle"
												size="xl"
												icon="system-uicons:reset"
												:ui="{
													base: 'cursor-pointer hover:bg-amber-200 focus-visible:bg-amber-300/40 dark:hover:text-gray-100 dark:focus-visible:text-gray-100 transition-1ll duration-200 ease-in-out',
												}"
												@click="
													resetAdvancedSearchParams
												" />
											<UButton
												label="Apply Filters"
												color="info"
												variant="solid"
												size="xl"
												icon="lucide:sliders-horizontal"
												type="button"
												:ui="{
													base: 'hover:bg-info/20 cursor-pointer focus-visible:bg-info/20 dark:hover:text-gray-100 dark:focus-visible:text-gray-100 transition-1ll duration-200 ease-in-out',
												}"
												@click="" />
										</div>
									</div>
								</template>
							</UCollapsible>
						</div>
					</div>
				</div>
			</section>
		</ClientOnly>
	</div>
	<ClientOnly>
		<template #fallback>
			<div
				class="container pt-8 px-4 sm:px-6 lg:px-14 mx-auto">
				Loading results....
			</div>
		</template>
		<div
			class="container pt-8 px-4 sm:px-6 lg:px-14 mx-auto">
			<div
				class="flex flex-col lg:flex-row items-center gap-4 lg:gap-0 justify-between mb-8">
				<div class="flex items-center gap-3">
					<UIcon
						name="i-heroicons-map-pin"
						class="size-5 text-info" />
					<h2 class="text-xl font-semibold text-foreground">
						9 Lounges Found
					</h2>
				</div>
				<div
					class="flex items-center gap-2 text-sm text-muted-foreground">
					<UIcon
						name="material-symbols:star-outline"
						class="size-4 text-warning" />
					<span>Sorted by name</span>
				</div>
			</div>
		</div>
		<div
			class="container pt-16 pb-0 px-4 sm:px-6 lg:px-14 mx-auto grid lg:grid-cols-3 gap-6">
			<LoungeCard
				v-for="item in loungeResultsGrid"
				:title="item.title"
				:airport="item.airport"
				:airportCode="item.airportCode"
				:rating="item.rating"
				:image="item.image"
				:amenities="item.amenities"
				:hours="item.hours"
				:link="item.link" />
		</div>
		<div
			class="container pt-0 pb-16 sm:px-6 lg:px-14 mb-20 mx-auto gap-6">
			<div
				class="w-full flex flex-col lg:flex-row justify-center lg:justify-between items-center gap-3 px-4">
				<div
					class="flex flex-col lg:flex-row gap-4 lg:gap-2 items-center">
					<div>
						<span class="text-sm text-muted-foreground mr-3"
							>Show per page:</span
						>
						<USelect
							:ui="{
								trailingIcon:
									'group-data-[state=open]:rotate-180 transition-transform duration-200',
							}"
							v-model="currentySelectedItemsPerPage"
							:items="itemsPerPageDropdownOptions"
							color="info" />
					</div>
					<span
						class="ml-2 lg:ml-4 text-sm text-muted-foreground">
						Showing {{ currentySelectedItemsPerPage }} of
						{{ totalPages }}
					</span>
				</div>
				<UPagination
					:page="currentPage"
					:total="totalPages"
					:items-per-page="currentySelectedItemsPerPage"
					color="info"
					variant="subtle"
					active-color="info" />
			</div>
		</div>
	</ClientOnly>
</template>

<script setup lang="ts">
import type { Ref } from "vue";
import type { SelectItem } from "@nuxt/ui";
import type { CheckboxGroupItem } from "@nuxt/ui";

type LoungeResultsGridList = {
	title: string;
	airport: string;
	airportCode: string;
	rating: number;
	image: string;
	amenities: Array<string>;
	hours: string;
	link: string;
};

const SearchText: Ref<string> = ref("");
const AdvancedSearchModalOpen: Ref<boolean> = ref(false);
const toggleAdvancedSearchModal = (): void => {
	AdvancedSearchModalOpen.value =
		!AdvancedSearchModalOpen.value;
};
const resetAdvancedSearchParams = (): void => {
	alert("Search Params Reset!");
};
const amenityItems = ref<CheckboxGroupItem[]>([
	{
		label: "Wi-Fi",
		value: "wifi",
	},
	{
		label: "Dining",
		value: "dining",
	},
	{
		label: "Showers",
		value: "showers",
	},
	{
		label: "Spa",
		value: "spa",
	},
	{
		label: "Business Center",
		value: "businesscenter",
	},
]);
const checkedAmenityItem = ref([]);

const sortingCriteria = ref([
	{
		label: "Most Recent",
		value: "timing",
	},
	{
		label: "Rating (High - Low)",
		value: "rating",
	},
	{
		label: "Name (A - Z)",
		value: "name",
	},
	{
		label: "Airport Name (A - Z)",
		value: "airport_name",
	},
] satisfies SelectItem[]);

const ratingCriteria = ref([
	{
		label: "4+ Stars",
		value: ">4",
	},
	{
		label: "3+ Stars",
		value: "3-4",
	},
	{
		label: "2+ Stars",
		value: "2-3",
	},
	{
		label: "Less than 1 Star",
		value: "0-2",
	},
] satisfies SelectItem[]);

const openingHoursCriteria = ref([
	{
		label: "24 Hours",
		value: "00:00 - 23:59",
	},
	{
		label: "Morning (12:00 a.m. - 12:00 p.m.)",
		value: "00:00 - 12:00",
	},
	{
		label: "Evening (12:00 p.m. - 12:00 a.m.)",
		value: "12:00 - 23:59",
	},
] satisfies SelectItem[]);

const loungeResultsGrid: Array<LoungeResultsGridList> = [
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
	{
		title: "Emirates First Class Lounge",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		rating: 4.8,
		image: "/placeholder_lounges/lounge-1.jpg",
		amenities: ["WiFi", "Dining", "Showers", "Spa"],
		hours: "24/7",
		link: "#",
	},
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
	{
		title: "Emirates First Class Lounge",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		rating: 4.8,
		image: "/placeholder_lounges/lounge-1.jpg",
		amenities: ["WiFi", "Dining", "Showers", "Spa"],
		hours: "24/7",
		link: "#",
	},
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
	{
		title: "Emirates First Class Lounge",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		rating: 4.8,
		image: "/placeholder_lounges/lounge-1.jpg",
		amenities: ["WiFi", "Dining", "Showers", "Spa"],
		hours: "24/7",
		link: "#",
	},
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
];

const itemsPerPageDropdownOptions: Ref<number[]> = ref([
	5, 10, 25, 50,
]);
const currentySelectedItemsPerPage: Ref<number> = ref(
	itemsPerPageDropdownOptions.value[0] ?? 5
);
const totalPages: Ref<number> = ref(100);
const currentPage: Ref<number> = ref(2);
</script>

<style scoped></style>
