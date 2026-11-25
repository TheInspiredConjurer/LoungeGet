<template>
	<section id="country_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{root: 'min-h-full'}">
				<template #header>
					<div class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1 class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Countries
						</h1>

						<UButton color="info" size="xl" label="Add Country" :to="{name: 'admin-reference-country-add'}"
							leadingIcon="mdi:plus-circle-outline" :ui="{
								base: 'justify-center lg:justify-start',
							}" />
					</div>
				</template>

				<template #default>
					<div class="w-full mb-4 flex gap-4">
						<UInput color="info" v-model.trim.nullable="searchQuery"
							@input="(e: Event) => updateSearchQuery((e.target as HTMLInputElement).value)"
							placeholder="Search by Country Name or Geoname ID" :ui="{root: 'w-full', trailing: 'pe-1'}" size="xl">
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
					<UTable v-else ref="CountryTable" v-model:pagination="CountryPagination" sticky="header" :data="countryData"
						:empty="tableEmptyMessage" :columns="CountryDataColumns" :column-filters-options="{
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
								:items-per-page.number="CountryTable?.tableApi?.getState()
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
import {ModalsConfirmationModal, ModalsPendingModal} from "#components";
import {useRoute} from "#app";
import type {Country} from "~/types/reference";
import {FetchError} from "ofetch"
import type {LocationQueryRaw} from "vue-router";
useSeoMeta({title: "Countrys List"});

definePageMeta({
	title: "country_list",
	layout: "admin-facing",
});

const decisionModal=useOverlay().create(
	ModalsConfirmationModal,
);
const toast=useToast();
const pendingModal=useOverlay().create(ModalsPendingModal);

const route=useRoute();
const tableDataLoading: Ref<boolean>=ref(false);
const tableEmptyMessage: Ref<string>=ref("");
const selectedSortOrder: Ref<SortingState>=ref([]);

const countryData: Ref<Country[]|undefined>=
	ref(undefined);

const totalPages: Ref<number>=ref(0);

const CountryTable=useTemplateRef("CountryTable");

const CountryDataColumns: TableColumn<Country>[]=[
	{
		accessorKey: "id",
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
		accessorKey: "geoname_id",
		header: ({column}) => {
			const isSorted=column.getIsSorted();
			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Geoname ID",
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
		accessorKey: "name",
		header: ({column}) => {
			const isSorted=column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Name",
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
			row.getValue("name")!==null
				? row.getValue("name")
				:"-",

		meta: {class: {th: "pe-15", td: "text-xl pe-15"}},
	},
	{
		accessorKey: "iso2",
		header: "ISO2 Code",
		meta: {
			class: {
				th: "pe-20",
				td: "font-medium text-xl pe-30",
			},
		},
	},

	{
		accessorKey: "iso3",
		header: "ISO3 Code",
		meta: {
			class: {
				th: "pe-20",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "iso_numeric",
		header: "ISO Numeric Code",
		meta: {
			class: {
				th: "pe-8",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "capital",
		header: "Capital",
		// cell: ({row}) => ((row.getValue("capital")||((row.getValue("capital") as String).trim()))??"-"),
		meta: {
			class: {
				th: "text-center pe-30",
				td: "text-center font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "subdivision_count",
		header: "Subdivisions",
		meta: {class: {th: "pe-30", td: "text-xl pe-30"}},
	},
	{
		accessorKey: "city_count",
		header: "Cities",
		meta: {class: {th: "pe-30", td: "text-xl pe-30"}},
	},

	{
		accessorKey: "area_sq_km",
		header: `Area
					(sq. km.)`,
		meta: {class: {th: "pe-30", td: "pe-30 text-xl"}},
	},
	{
		accessorKey: "population",
		header: "Population",
		meta: {class: {th: "pe-30", td: "text-xl"}},
	},
	{
		accessorKey: "tld",
		header: `ccTLD
		(country code top-level-domain)`,
		cell: ({row}) => (row.getValue("tld")??"-"),

		meta: {class: {th: "text-center", td: "pe-30 text-xl"}},
	},
	{
		accessorKey: "currency_name",
		header: "Currency",
		cell: ({row}) => (row.getValue("currency_name")??"-"),
		meta: {class: {th: "pe-30", td: "text-xl"}},
	},
	{
		accessorKey: "currency_code",
		header: "Currency Code",
		cell: ({row}) => (row.getValue("currency_code")??"-"),
		meta: {class: {th: "pe-30", td: "text-xl"}},
	},
	{
		accessorKey: "phone_prefix",
		header: "Phone Number Prefix",
		cell: ({row}) => (row.getValue("phone_prefix")??"-"),
		meta: {class: {th: "", td: "pe-30 text-xl"}},
	},
	{
		accessorKey: "languages",
		header: "Languages",
		cell: ({row}) => ((row.getValue("languages") as string[]).length!==0)? (row.getValue("languages") as string[]).map((language, index) => {return `${language}, `}):"-",
		meta: {class: {th: "pe-30", td: "text-xl"}},
	},
	{
		accessorKey: "neighbours",
		header: "Neighbours",
		cell: ({row}) => ((row.getValue("neighbours") as string[]).length!==0)? (row.getValue("neighbours") as string[]).map((language, index) => {return `${language}, `}):"-",
		meta: {class: {th: "pe-30", td: "text-xl"}},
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
							name: 'admin-reference-country-edit',
							params: {id: row.getValue("id")}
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
							await deleteCountry(parseInt(row.getValue("id")), row.getValue("name"));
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
const CountryPagination=ref({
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

const deleteCountry=async (id: number, name: string): Promise<void> => {
	const instance=decisionModal.open({admin: true, id: id, modelType: "Country", name: name, title: "Delete Country", description: "Are you sure you want to delete this country?", confirmActionMessage: "Delete", confirmActionButtonColor: "error", deletionAction: true});
	const result=await instance.result;
	if (result) {
		pendingModal.open();
		try {
			const response: {
				total_items: number;
				total_pages: number;
				next: string;
				previous: string;
				results: [];
			}=await useClientSideFetch(
				`/references/countries/${id}/`, {method: "DELETE"}
			);
			toast.add({
				title:
					"Country Deleted Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});
			console.log(response);
			const initialQuery: LocationQueryRaw={
				...route.query,
			};

			const normalizedQuery=
				restoreTableStateFromQuery(initialQuery);

			await navigateTo({
				name: "admin-reference-countries",
				query: normalizedQuery,
				replace: true,
			});
			await callAPI(normalizedQuery);
		}
		catch (error: any) {
			const responseError: FetchError=error;
			console.log(responseError);
			console.log(responseError.data);
			toast.add({
				title: `Error!`,
				description: `${error||"Unknown error"}`,
				color: "error",
				duration: 5000,
			});
		}
		finally {
			pendingModal.close();
		}

	}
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
		"country_id",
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
	CountryPagination.value.pageIndex=currentPage.value-1;
	CountryPagination.value.pageSize=PageSize.value;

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

				CountryPagination.value.pageIndex=0;
			}

			break;
		}

		case "page": {
			currentPage.value=parsePage(args);

			// TanStack pagination is zero-based.
			// URL / UPagination are one-based.
			CountryPagination.value.pageIndex=
				currentPage.value-1;

			newQuery.page=String(currentPage.value);

			break;
		}

		case "per_page": {
			const newPageSize=Number(args);

			PageSize.value=newPageSize;
			CountryPagination.value.pageSize=newPageSize;

			currentPage.value=1;
			CountryPagination.value.pageIndex=0;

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

				CountryPagination.value.pageIndex=0;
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
		name: "admin-reference-countries",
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
			results: Country[];
		}=await useClientSideFetch(
			"/references/countries/",
			{
				query,
			},
		);
		console.log(response);

		if (response.total_items===0) {
			countryData.value=undefined;
			totalPages.value=1;

			tableEmptyMessage.value=
				"No countrys match the given query. Please refine your query.";
		} else {
			countryData.value=response.results;
			totalPages.value=response.total_pages;

			// Clear an old error/empty message.
			tableEmptyMessage.value="";
		}
	} catch (exception) {
		const error=exception as FetchError;

		countryData.value=undefined;

		tableEmptyMessage.value=
			error.data?.detail??
			"Unable to load countries.";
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
