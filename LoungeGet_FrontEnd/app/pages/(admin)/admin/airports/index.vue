<template>
	<section id="airport_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{root: 'min-h-full'}">
				<template #header>
					<div class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1 class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Airports
						</h1>
						<UButton color="info" size="xl" label="Add Airport" :to="{ name: 'admin-airport-add' }"
							leadingIcon="mdi:plus-circle-outline" :ui="{
								base: 'justify-center lg:justify-start',
							}" />
					</div>
				</template>

				<template #default>
					<div class="w-full mb-4 flex gap-4">
						<UInput color="info" v-model.trim="searchQuery"
							@input="(e: Event) => updateSearchQuery((e.target as HTMLInputElement).value)"
							placeholder="Search by Airport Name or IATA code" :ui="{root: 'w-full', trailing: 'pe-1'}" size="xl">
							<template v-if="searchQuery?.length" #trailing>
								<UButton color="neutral" variant="link" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="
										() => {
											searchQuery=null;
											updateTableState('searchQuery', null)
										}
									" />
							</template>
						</UInput>
					</div>
					<div v-if="tableDataLoading">
						<SkeletonsAdminTableLoadingSkeleton />
					</div>
					<UTable v-else ref="AirportTable" v-model:pagination="AirportPagination" sticky="header" :data="airportData"
						:empty="tableEmptyMessage" :columns="AirportDataColumns" :column-filters-options="{
							manualFiltering: false,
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
							<USelect color="info" v-model="PageSize" :items="PageSizeOptions"
								@change="updateTableState('per_page', PageSize)" :ui="{
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
								}" class="w-18" />
							<h3 class="font-medium">per page</h3>
						</div>
						<div>
							<UPagination color="info" active-color="info" :sibling-count="2" :page="currentPage"
								:items-per-page.number="AirportTable?.tableApi?.getState()
									.pagination.pageSize
									" :total="totalPages" @update:page="
										(p) => updateTableState('page', p)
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
import {ModalsUserConfirmationModal, ModalsPendingModal} from "#components";
import {useRoute} from "#app";
import type {Airport} from "~/types/airport";
import {FetchError} from "ofetch"
import type {LocationQueryRaw} from "vue-router";
useSeoMeta({title: "Airports List"});

definePageMeta({
	title: "airports_list",
	layout: "admin-facing",
});

const decisionModal=useOverlay().create(
	ModalsUserConfirmationModal,
);
const toast=useToast();
const pendingModal=useOverlay().create(ModalsPendingModal);

const route=useRoute();
const tableDataLoading: Ref<boolean>=ref(false);
const tableEmptyMessage: Ref<string>=ref("");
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
					updateTableState('sort', selectedSortOrder.value[0]);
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
					updateTableState('sort', selectedSortOrder.value[0]);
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
					updateTableState('sort', selectedSortOrder.value[0]);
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
						to: {
							name: 'admin-airport-edit',
							params: {id: row.getValue("airport_id")}
						},
						ui: {
							base: "cursor-pointer group focus-visible:bg-amber-200 dark:focus-visible:bg-amber/60",
							leadingIcon: "dark:group-focus:text-white",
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
let debouncedSearchTimeOutValue: ReturnType<typeof setTimeout>|undefined;

const DEBOUNCE_DELAY: number=
	useRuntimeConfig().public.DEFAULT_DEBOUNCE_TIMER;

const PageSize: Ref<number>=ref(10);
const currentPage: Ref<number>=ref(1);
const AirportPagination=ref({
	pageIndex: currentPage.value-1,
	pageSize: PageSize.value,
});

const PageSizeOptions=ref([10, 25, 50, 100]);


const cancelPendingSearch=(): void => {
	if (debouncedSearchTimeOutValue) {
		clearTimeout(debouncedSearchTimeOutValue);
		debouncedSearchTimeOutValue=undefined;
	}
};
const parsePage=(value: unknown): number => {
	const n=Number(value);

	return !Number.isFinite(n)||n<1
		? 1
		:Math.floor(n);
};


const getQueryString=(value: unknown): string => {
	if (Array.isArray(value)) {
		return value[0]??"";
	}

	return typeof value==="string"? value:"";
};

const deleteAirport=async (id: number, model: string, name: string): Promise<void> => {
	const instance=decisionModal.open({admin: true, id: id, model: model, name: name, title: "Delete Airport", description: "Are you sure you want to delete this airport?", confirmActionMessage: "Delete", confirmActionButtonColor: "error"});

	const result=await instance.result;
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
	// toast.add({
	// 	title: ``,
	// 	color: 'success',
	// 	id: 'decisionModal-dismiss'
	// })
	else {
		decisionModal.close();
	}
}

const restoreTableStateFromQuery=(
	query: LocationQueryRaw,
): LocationQueryRaw => {
	const querySearch=getQueryString(query.q);

	if (querySearch) {
		searchQuery.value=querySearch;
		query.q=querySearch;
	} else {
		searchQuery.value="";
		delete query.q;
	}

	if (Object.hasOwn(query, "per_page")) {
		const requestedSize=Number(query.per_page);

		const acceptedSize=
			[...PageSizeOptions.value]
				.reverse()
				.find(size => size<=requestedSize)
			??10;

		PageSize.value=acceptedSize;
		query.per_page=String(acceptedSize);
	}

	if (Object.hasOwn(query, "page")) {
		currentPage.value=parsePage(query.page);
		query.page=String(currentPage.value);
	} else {
		currentPage.value=1;
	}


	const ALLOWED_SORTING_FIELDS=[
		"airport_id",
		"iata_code",
		"scheduled_service",
	];

	const sortQuery=getQueryString(query.sort);

	if (!sortQuery) {
		selectedSortOrder.value=[];
		delete query.sort;
	} else {
		const desc=sortQuery.startsWith("-");
		const id=desc? sortQuery.slice(1):sortQuery;

		if (ALLOWED_SORTING_FIELDS.includes(id)) {
			selectedSortOrder.value=[
				{
					id,
					desc,
				},
			];
			query.sort=desc? `-${id}`:id;
		} else {
			selectedSortOrder.value=[];
			delete query.sort;
		}
	}

	// Keep pagination state in sync with restored URL state.
	AirportPagination.value.pageIndex=currentPage.value-1;
	AirportPagination.value.pageSize=PageSize.value;

	return query;

};

const updateTableState=async (
	type: "searchQuery"|"page"|"per_page"|"sort",
	args: any,
): Promise<void> => {
	if (type!=="searchQuery") {
		cancelPendingSearch();
	}
	const newQuery: LocationQueryRaw={
		...route.query,
	};

	switch (type) {
		case "searchQuery": {
			const newSearchQuery=String(args??"").trim();

			const previousQuery=getQueryString(newQuery.q);

			if (newSearchQuery) {
				newQuery.q=newSearchQuery;
			} else {
				delete newQuery.q;
			}

			if (newSearchQuery!==previousQuery) {
				currentPage.value=1;
				newQuery.page="1";

				AirportPagination.value.pageIndex=0;
			}

			break;
		}

		case "page": {
			currentPage.value=parsePage(args);

			// TanStack pagination is zero-based.
			// URL / UPagination are one-based.
			AirportPagination.value.pageIndex=
				currentPage.value-1;

			newQuery.page=String(currentPage.value);

			break;
		}

		case "per_page": {
			const newPageSize=Number(args);

			PageSize.value=newPageSize;
			AirportPagination.value.pageSize=newPageSize;

			currentPage.value=1;
			AirportPagination.value.pageIndex=0;

			newQuery.per_page=String(newPageSize);
			newQuery.page="1";

			break;
		}

		case "sort": {
			const previousSort=getQueryString(route.query.sort);

			const sort=selectedSortOrder.value[0];

			const newSort=sort
				? sort.desc
					? `-${sort.id}`
					:sort.id
				:undefined;

			if (newSort) {
				newQuery.sort=newSort;
			} else {
				delete newQuery.sort;
			}

			if (previousSort!==(newSort??"")) {
				currentPage.value=1;
				newQuery.page="1";

				AirportPagination.value.pageIndex=0;
			}

			break;
		}
	}

	await navigateTo({
		name: route.name,
		query: newQuery,
		replace: true,
	});

	await callAPI(newQuery);
};


const updateSearchQuery=(
	immediateQuery: string|null,
): void => {
	if (debouncedSearchTimeOutValue) {
		clearTimeout(debouncedSearchTimeOutValue);
	}

	debouncedSearchTimeOutValue=setTimeout(async () => {
		debouncedSearchTimeOutValue=undefined;

		await updateTableState(
			"searchQuery",
			immediateQuery,
		);
	}, DEBOUNCE_DELAY);
};

onMounted(async () => {
	const initialQuery: LocationQueryRaw={
		...route.query,
	};

	const normalizedQuery=
		restoreTableStateFromQuery(initialQuery);

	await navigateTo({
		name: "admin-airports",
		query: normalizedQuery,
		replace: true,
	});

	await callAPI(normalizedQuery);
});


const callAPI=async (
	query: LocationQueryRaw,
): Promise<void> => {
	tableDataLoading.value=true;

	try {
		const response: {
			total_items: number;
			total_pages: number;
			next: string|null;
			previous: string|null;
			results: Airport[];
		}=await useClientSideFetch(
			"/loungeget_admin/paginated-airport-list-for-admin/",
			{
				query,
			},
		);

		if (response.total_items===0) {
			airportData.value=undefined;
			totalPages.value=1;

			tableEmptyMessage.value=
				"No airports match the given query. Please refine your query.";
		} else {
			airportData.value=response.results;
			totalPages.value=response.total_pages;

			// Clear an old error/empty message.
			tableEmptyMessage.value="";
		}
	} catch (exception) {
		const error=exception as FetchError;

		airportData.value=undefined;

		tableEmptyMessage.value=
			error.data?.detail??
			"Unable to load airports.";
	} finally {
		tableDataLoading.value=false;
	}
};



// Cleanup debounding timers
onBeforeUnmount(() => {
	if (debouncedSearchTimeOutValue) {
		clearTimeout(debouncedSearchTimeOutValue);
	}
});

</script>

<style lang="scss" scoped></style>
