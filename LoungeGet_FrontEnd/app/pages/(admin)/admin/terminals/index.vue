<template>
	<section id="airport_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{root: 'min-h-full'}">
				<template #header>
					<div class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1 class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Terminals
						</h1>
						<UButton color="info" size="xl" label="Add Terminal" to="/admin/terminals/add-or-edit/"
							leadingIcon="mdi:plus-circle-outline" :ui="{
								base: 'justify-center lg:justify-start',
							}" />
					</div>
				</template>

				<template #default>
					<div class="w-full mb-4 flex gap-4">
						<UInput color="info" v-model.trim="searchQuery" placeholder="Search by Airport Name or IATA code"
							:ui="{root: 'w-full', trailing: 'pe-1'}" size="xl">
							<template v-if="searchQuery?.length" #trailing>
								<UButton color="neutral" variant="link" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="
										() => {
											searchQuery=null;
										}
									" />
							</template>
						</UInput>
					</div>
					<div v-if="tableDataLoading">
						<SkeletonsAdminTableLoadingSkeleton />
					</div>
					<UTable v-else ref="AirportTable" v-model:pagination="AirportPagination" sticky :data="airportData"
						:columns="AirportDataColumns" :column-filters-options="{
							manualFiltering: false
						}" :pagination-options="{
							manualPagination: true,
							pageCount: -1,
							autoResetPageIndex: true,
						}" v-model:sorting="selectedSortOrder" :sorting-options="{
							manualSorting: true,
						}" class="flex-1 max-h-screen [&_tbody_tr:hover]:bg-info-500/10 dark:[&_tbody_tr:hover]:bg-info/25 [&_tbody_tr]:transition-colors [&_tbody_tr]:duration-200 ease-in-out" />
				</template>

				<template #footer>
					<div v-if="tableDataLoading">
						<SkeletonsAdminBottomBarPaginationPerPageLoadingSkeleton />
					</div>
					<div v-else
						class="flex flex-col lg:flex-row items-center lg:items-center justify-between w-full gap-10 lg:gap-0">
						<div class="flex items-center gap-2 mt-4 lg:mt-0">
							<USelect color="info" v-model="PageSize" :items="PageSizeOptions" :ui="{
								trailingIcon:
									'group-data-[state=open]:rotate-180 transition-transform duration-200',
							}" @update:model-value="
								AirportTable?.tableApi.setPageSize(
									PageSize,
								)
								" class="w-18" />
							<h3 class="font-medium">per page</h3>
						</div>
						<div>
							<UPagination color="info" active-color="info" :sibling-count="2" :page="currentPage"
								:items-per-page.number="AirportTable?.tableApi?.getState()
									.pagination.pageSize
									" :total="totalPages" @update:page="
										(p) => updatePaginationState(p)
									" />
						</div>
					</div>
				</template>
			</UCard>
		</div>
	</section>
</template>

<script setup lang="ts">
import type {TableColumn} from "@nuxt/ui";
import {h, resolveComponent} from "vue";
import type {SortingState} from "@tanstack/vue-table";
import {ModalsConfirmationModal,  ModalsPendingModal} from "#components";
import {useRoute} from "#app";
import type {Airport} from "~/types/airport";
useSeoMeta({title: "Airports List"});

definePageMeta({
	title: "airports_list",
	layout: "admin-facing",
});

const decisionModal=useOverlay().create(
	ModalsConfirmationModal,
);
const pendingModal=useOverlay().create(ModalsPendingModal);

const route=useRoute();
const tableDataLoading: Ref<boolean>=ref(false);
const selectedSortOrder: Ref<SortingState>=ref([]);

const airportData: Ref<Airport[]|undefined>=
	ref(undefined);

const totalPages: Ref<number>=ref(0);

const AirportTable=useTemplateRef("AirportTable");

const AirportDataColumns: TableColumn<Airport>[]=[
	{
		accessorKey: "airport_id",
		header: ({column}) => {
			const isSorted=column.getIsSorted();
			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "ID",
				icon: isSorted==="asc"
					? "i-lucide-arrow-up-narrow-wide"
					:isSorted==="desc"
						? "i-lucide-arrow-down-wide-narrow"
						:"i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () => {
					if (isSorted==="desc") {
						column.clearSorting();
					} else {
						column.toggleSorting(isSorted==="asc");
					}
				},
			});
		},

		meta: {
			class: {th: "pe-10", td: "font-bold text-xl pe-10"},
		},
	},
	{
		accessorKey: "iata_code",
		header: ({column}) => {
			const isSorted=column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "IATA",
				icon: isSorted
					? isSorted==="asc"
						? "i-lucide-arrow-up-narrow-wide"
						:"i-lucide-arrow-down-wide-narrow"
					:"i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () => {
					if (isSorted==="desc") {
						column.clearSorting();
					} else {
						column.toggleSorting(isSorted==="asc");
					}
				},
			});
		},
		cell: ({row}) =>
			row.getValue("iata_code")!==null
				? row.getValue("iata_code")
				:"-",

		meta: {class: {th: "pe-15", td: "text-xl pe-15"}},
	},
	{
		accessorKey: "name",
		header: "Name",
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "country.name",
		header: "Country",
		meta: {class: {th: "pe-30", td: "text-xl pe-30"}},
	},
	{
		accessorKey: "subdivision.name",
		accessorFn: (originalRow: Airport) => {
			return originalRow.subdivision?.name??"-";
		},
		header: "Subdivision",
		meta: {class: {th: "pe-30", td: "text-xl pe-30"}},
	},
	{
		accessorKey: "city.name",
		accessorFn: (originalRow: Airport) => {
			return originalRow.city?.name??"-";
		},
		header: "City",
		meta: {class: {th: "pe-30", td: "text-xl pe-30"}},
	},
	{
		accessorKey: "elevation",
		header: "Elevation (ft)",
		accessorFn: (originalRow: Airport) => {
			return originalRow.elevation_in_feet??"-";
		},
		meta: {class: {th: "pe-30", td: "text-xl"}},
	},
	{
		accessorKey: "airport_type",
		header: "Airport Type",
		cell: ({cell}) => {
			const airportType=
				cell.getValue() as Airport["airport_type"];
			let computedAirportType: {
				name: string|null;
				color: string|null;
				icon: string|null;
			}={name: null, color: null, icon: null};
			switch (airportType) {
				case "large_airport":
					computedAirportType.name="LARGE";
					computedAirportType.color=
						"bg-blue-600 text-white";
					computedAirportType.icon="fa7-solid:plane";
					break;

				case "medium_airport":
					computedAirportType.name="MEDIUM";
					computedAirportType.color=
						"bg-green-600 text-white";
					computedAirportType.icon=
						"fa7-solid:plane-departure";
					break;

				case "small_airport":
					computedAirportType.name="SMALL";
					computedAirportType.color=
						"bg-orange-500 text-white";
					computedAirportType.icon=
						"fa7-solid:plane-arrival";
					break;

				case "heliport":
					computedAirportType.name="HELIPORT";
					computedAirportType.color=
						"bg-pink-600 text-white";
					computedAirportType.icon="fa7-solid:helicopter";
					break;

				case "seaplane":
					computedAirportType.name="SEAPLANE";
					computedAirportType.color=
						"bg-teal-500 text-white";
					computedAirportType.icon="fa7-solid:helicopter";
					break;

				case "balloonport":
					computedAirportType.name="BALOONPORT";
					computedAirportType.color=
						"bg-yellow-400 text-black";
					computedAirportType.icon="mdi:airballoon-outline";
					break;

				case "closed":
					computedAirportType.name="CLOSED";
					computedAirportType.color=
						"bg-gray-600 text-white";
					computedAirportType.icon="mdi:airplane-alert";
					break;

				default:
					computedAirportType.name="UNKNOWN";
					computedAirportType.color=
						"bg-gray-300 text-black";
					computedAirportType.icon="fa7-solid:question";
					break;
			}

			return h(resolveComponent("UBadge"), {
				label: computedAirportType.name,
				icon: computedAirportType.icon,
				variant: "solid",
				class: `${computedAirportType.color} uppercase rounded-full gap-2`,
			});
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "latitude",
		header: "Latitude",
		meta: {class: {th: "pe-30", td: "text-xl"}},
	},
	{
		accessorKey: "longitude",
		header: "Longitude",
		meta: {class: {th: "pe-30", td: "text-xl"}},
	},
	{
		accessorKey: "scheduled_service",
		header: ({column}) => {
			const isSorted=column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Scheduled Services?",
				icon: isSorted
					? isSorted==="asc"
						? "i-lucide-arrow-up-narrow-wide"
						:"i-lucide-arrow-down-wide-narrow"
					:"i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () => {
					if (isSorted==="desc") {
						column.clearSorting();
					} else {
						column.toggleSorting(isSorted==="asc");
					}
				},
			});
		},
		cell: ({cell}) => {
			const verifiedEmail=
				cell.getValue() as Airport["scheduled_service"];

			const color=
				verifiedEmail===true? "success":"error";
			const icon=
				verifiedEmail===true
					? "material-symbols:check-circle"
					:"i-lucide-x-circle";

			return h(resolveComponent("UBadge"), {
				color,
				icon,
				variant: "subtle",
				class: "capitalize rounded-full",
				size: "xl",
			});
		},
		sortingFn: (rowA, rowB) => {
			return (
				Number(rowA.original.scheduled_service)-
				Number(rowB.original.scheduled_service)
			);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-center text-xl pe-30",
			},
		},
	},
	{
		id: "actions",
		header: "Actions",
		cell: ({row}) => {
			return h(
				"span",
				{class: "flex items-center justify-center gap-4"},
				[
					h(resolveComponent("UButton"), {
						type: "button",
						icon: "i-lucide-pencil",
						variant: "subtle",
						color: "warning",
						ui: {
							base: "cursor-pointer group focus-visible:bg-amber-200 dark:focus-visible:bg-amber/60",
							leadingIcon: "dark:group-focus:text-white",
						},
						onClick: () => {
							console.log(
								"Editing row number --> ",
								row.getValue("airport_id"),
							);
						},
					}),
					h(resolveComponent("UButton"), {
						type: "button",
						icon: "material-symbols:delete-forever-outline",
						variant: "subtle",
						color: "error",
						ui: {
							base: "cursor-pointer group focus-visible:bg-red-200 dark:focus-visible:bg-red/60",
						},
						onClick: async (e: Event) => {
							await deleteAirport(parseInt(row.getValue("airport_id")), "Airport", row.getValue("name"));
						},
					}),
				],
			);
		},
		meta: {
			class: {th: "text-center", td: "text-center gap-2"},
		},
	},
];
const searchQuery: Ref<string|null>=ref(null);
const debouncedSearchQuery: Ref<string|null>=ref("");
const debounceTimerRef: Ref<null|number>=ref(null);

const DEBOUNCE_DELAY: number=
	useRuntimeConfig().public.DEFAULT_DEBOUNCE_TIMER;

const PageSize=ref(10);
const currentPage: Ref<number>=ref(1);
const AirportPagination=ref({
	pageIndex: currentPage.value-1,
	pageSize: PageSize.value,
});

const PageSizeOptions=ref([10, 25, 50, 100]);

const parsePage=(value: unknown): number => {
	const n=Number(value)
	return Number.isNaN(n)||n<1? 1:Math.floor(n)
}

const deleteAirport=async (id: number, model: string, name: string): Promise<void> => {
	const instance=decisionModal.open({id, model, name});

	const result=await instance.result;
	console.log(result);
	if (result) {
		const response: {
			total_items: number;
			total_pages: number;
			next: string;
			previous: string;
			results: [];
		}=await useClientSideFetch(
			"/loungeget_admin/paginated-airport-list-for-admin/", {method: "DELETE"}
		);
		console.log(response);
	}
	else {
		// console.log(1);
		// return 1;
	}

	// const shouldIncrement=await instance.result

	// if (shouldIncrement) {
	// 	count.value++

	// 	toast.add({
	// 		title: `Success: ${shouldIncrement}`,
	// 		color: 'success',
	// 		id: 'decisionModal-success'
	// 	})

	// 	// Update the count
	// 	decisionModal.patch({
	// 		count: count.value
	// 	})
	// 	return
	// }

	// toast.add({
	// 	title: `Dismissed: ${shouldIncrement}`,
	// 	color: 'error',
	// 	id: 'decisionModal-dismiss'
	// })
}

watch(selectedSortOrder, async (sortOrder: SortingState) => {
	const prevSort=route.query.sort as string|undefined;

	const currentSort={...route.query};

	const sort=sortOrder[0];

	const newSort=sort
		? sort.desc
			? `-${sort.id}`
			:sort.id
		:undefined;

	if (!newSort) {
		delete currentSort.sort;
	} else {
		currentSort.sort=newSort;
	}

	if (prevSort!==newSort) {
		currentSort.page="1";
	}

	await navigateTo({
		name: "admin-airports",
		query: currentSort,
		replace: true,
	});

	callAPI(currentSort);
});

// Debounce searchQuery
watch(searchQuery, (newQuery) => {
	tableDataLoading.value=true;

	if (debounceTimerRef.value)
		clearTimeout(debounceTimerRef.value);

	debounceTimerRef.value=setTimeout(() => {
		debouncedSearchQuery.value=newQuery;
	}, DEBOUNCE_DELAY);
});

// Perform search after the query is debounced
watch(debouncedSearchQuery, async (currentQuery) => {
	const trimmed=currentQuery?.trim()??'';

	const newQuery={...route.query};

	if (trimmed) {
		newQuery.q=trimmed;
	}
	else {
		delete newQuery.q;
	}

	const prevTerm=(route.query.q as string|undefined)??'';

	if (prevTerm!==trimmed) newQuery.page='1';

	// ---- navigate + fetch ----
	await navigateTo({
		name: 'admin-airports',
		query: newQuery,
		replace: true,
	})

	// after navigation the `watch` on route.query.page will set
	// `currentPage.value` to `1` (or whatever the URL now holds)
	callAPI(newQuery)

	// keep the input model in sync with the URL
	searchQuery.value=trimmed||null
	tableDataLoading.value=false
})

watch(PageSize, async (newSize) => {
	AirportPagination.value.pageSize=newSize;
	AirportPagination.value.pageIndex=1; // reset to first page (recommended)
	const newQuery={...route.query, per_page: AirportPagination.value.pageSize, }
	await navigateTo({
		name: "admin-airports",
		query: newQuery
	});
	callAPI(newQuery);
});

const updatePaginationState=async (page: number) => {
	const newQuery={...route.query, page: String(page)}

	await navigateTo({
		name: 'admin-airports',
		query: newQuery,
		replace: true,
	})

	// The route‑watch will update `currentPage` automatically,
	// but we can also set it directly for immediate UI feedback:
	currentPage.value=page

	callAPI(newQuery)
}

onMounted(() => {
	tableDataLoading.value=true;
	const query=route.query;
	callAPI(query);

});

const callAPI=async (query: any) => {
	tableDataLoading.value=true;
	const finalQuery={...query};
	const response: {
		total_items: number;
		total_pages: number;
		next: string;
		previous: string;
		results: [];
	}=await useClientSideFetch(
		"/loungeget_admin/paginated-airport-list-for-admin/",
		{query: finalQuery},
	);
	totalPages.value=response.total_pages;
	airportData.value=response.results;
	let spreadQuery={...finalQuery};
	if (Object.hasOwn(spreadQuery, "q")) {
		searchQuery.value=spreadQuery.q;
	}
	if (Object.hasOwn(spreadQuery, "per_page")) {
		PageSize.value=parsePage(spreadQuery.per_page);
	}
	if (Object.hasOwn(spreadQuery, "page")) {
		currentPage.value=parsePage(spreadQuery.page);
	}
	tableDataLoading.value=false;
};




// Cleanup debounding timers
onBeforeUnmount(() => {
	if (debounceTimerRef.value)
		clearTimeout(debounceTimerRef.value);
});

</script>

<style lang="scss" scoped></style>
