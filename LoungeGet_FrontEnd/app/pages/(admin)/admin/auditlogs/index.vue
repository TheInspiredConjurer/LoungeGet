<template>
	<section id="airport_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{root: 'min-h-full'}">
				<template #header>
					<h1 class="w-full text-center text-4xl sm:text-5xl py-4 font-semibold text-gray-900 truncate">
						Audit Logs
					</h1>
				</template>

				<template #default>
					<div class="w-full mb-4 flex gap-4">
						<UInput color="info" v-model.trim.nullable="searchQuery"
							@input="(e: Event) => updateSearchQuery((e.target as HTMLInputElement).value)"
							placeholder="Search by Logging action type or Affected Entity type"
							:ui="{root: 'w-full', trailing: 'pe-1'}" size="xl">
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
					<UTable v-else ref="LogsTable" v-model:pagination="AuditLogsPagination" sticky="header" :data="auditLogsData"
						:empty="tableEmptyMessage" :columns="AuditLogDataColumns" :column-filters-options="{
							manualFiltering: false,
						}" :pagination-options="{
							manualPagination: true,
							pageCount: -1,
							autoResetPageIndex: true,
						}" v-model:sorting="selectedSortOrder" :sorting-options="{
							manualSorting: true,
						}" class="flex-1 max-h-screen [&_tbody_tr:hover]:bg-info-500/10 dark:[&_tbody_tr:hover]:bg-info/25 [&_tbody_tr]:transition-colors [&_tbody_tr]:duration-200 ease-in-out">

						<template #expanded="{row}">
							<table class="table table-auto border-collapse ml-auto border-2">
								<thead>
									<tr>
										<th class="p-2 border-black border-2">Field</th>
										<th class="p-2 border-black border-2">Old value</th>
										<th class="p-2 border-black border-2">New value</th>
									</tr>
								</thead>

								<tbody>
									<!-- Non-UPDATED actions -->
									<template v-if="row.original.action_type!=='UPDATED'">
										<tr v-for="(key) in Object.keys(row.original.changes)" :key="key">
											<th class="p-2 border-black border-2">{{key}}</th>
											<td class="p-2 border-black border-2">
												{{row.original.changes[key]?.old??'-'}}
											</td>
											<td class="p-2 border-black border-2">
												{{row.original.changes[key]?.new??'-'}}
											</td>
										</tr>
									</template>

									<!-- UPDATED action -->
									<template v-else>
										<tr v-for="change in getUpdatedChanges(row.original)" :key="change.field">
											<th class="p-2 border-black border-2">
												{{change.field}}
											</th>

											<td class="p-2 border-black border-2">
												{{change.old??'-'}}
											</td>

											<td class="p-2 border-black border-2">
												{{change.new??'-'}}
											</td>
										</tr>
									</template>
								</tbody>
							</table>
						</template>
					</UTable>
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
							<UPagination color="info" active-color="info" :sibling-count="2" :page="currentPage" show-edges
								:items-per-page.number="LogsTable?.tableApi?.getState()
									.pagination.pageSize
									" :total="totalItems" @update:page="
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
import {useRoute} from "#app";
import type {AuditLog} from "~/types/auditlogs";
import {FetchError} from "ofetch"
import type {LocationQueryRaw} from "vue-router";
useSeoMeta({title: "Airports List"});

definePageMeta({
	title: "auditlogs_list",
	layout: "admin-facing",
});

const route=useRoute();
const tableDataLoading: Ref<boolean>=ref(false);
const tableEmptyMessage: Ref<string>=ref("");
const selectedSortOrder: Ref<SortingState>=ref([]);

const auditLogsData: Ref<AuditLog[]|undefined>=
	ref(undefined);

const totalItems: Ref<number>=ref(0);

const LogsTable=useTemplateRef("LogsTable");


const expanded: Ref<Record<number, boolean>|null>=ref(null);

const AuditLogDataColumns: TableColumn<AuditLog>[]=[
	{
		accessorKey: "auditlog_id",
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
		accessorKey: "entity_type",
		header: ({column}) => {
			const isSorted=column.getIsSorted();
			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Entity Type",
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
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "entity_id",
		header: "Entity ID",
		cell: ({row}) => row.getValue("entity_id")??"-",
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "actor",
		header: "Actor",
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "action_type",
		header: ({column}) => {
			const isSorted=column.getIsSorted();
			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Action Type",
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
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "actor_email",
		header: "Actor Email",
		cell: ({row}) => row.getValue("actor_email")??"-",
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "changes",
		header: "Changes",
		cell: ({row}) => {
			console.log(row.getValue("changes"));
			if (row.getValue("changes")) {
				const numberOfChanges=Number(Object.keys(row.getValue("changes"))?.length)
				return `${numberOfChanges} ${(numberOfChanges<=1)? 'change':'changes'}`
			}
			else return "-";
		},

		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "created_at",
		header: "Created",
		cell: ({row}) => formatDateTime(row.getValue("created_at")),
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		id: "expand",
		cell: ({row}) =>
			h(resolveComponent("UButton"), {
				color: 'neutral',
				variant: 'ghost',
				icon: 'i-lucide-chevron-down',
				square: true,
				'aria-label': 'Expand',
				ui: {
					leadingIcon: [
						'transition-transform',
						row.getIsExpanded()? 'duration-200 rotate-180 ease-in-out':''
					]
				},
				onClick: () => row.toggleExpanded()
			}),


		meta: {
			class: {td: "text-center gap-2"},
		},
	},
];

const getUpdatedChanges=(auditLog: AuditLog) => {
	if (auditLog.action_type!=='UPDATED') return [];

	return Object.entries(auditLog.changes).flatMap(([parentKey, fields]) =>
		Object.entries(fields).map(([fieldKey, value]) => ({
			field: `${parentKey}.${fieldKey}`,
			old: value.old,
			new: value.new
		}))
	);
};

const searchQuery: Ref<string|null>=ref(null);
let debouncedSearchTimeOutValue: ReturnType<typeof setTimeout>|undefined;

const DEBOUNCE_DELAY: number=
	useRuntimeConfig().public.DEFAULT_DEBOUNCE_TIMER;

const PageSize: Ref<number>=ref(10);
const currentPage: Ref<number>=ref(1);
const AuditLogsPagination=ref({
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
	AuditLogsPagination.value.pageIndex=currentPage.value-1;
	AuditLogsPagination.value.pageSize=PageSize.value;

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

				AuditLogsPagination.value.pageIndex=0;
			}

			break;
		}

		case "page": {
			currentPage.value=parsePage(args);

			// TanStack pagination is zero-based.
			// URL / UPagination are one-based.
			AuditLogsPagination.value.pageIndex=
				currentPage.value-1;

			newQuery.page=String(currentPage.value);

			break;
		}

		case "per_page": {
			const newPageSize=Number(args);

			PageSize.value=newPageSize;
			AuditLogsPagination.value.pageSize=newPageSize;

			currentPage.value=1;
			AuditLogsPagination.value.pageIndex=0;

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

				AuditLogsPagination.value.pageIndex=0;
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
		name: "admin-auditlogs",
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
			results: AuditLog[];
		}=await useClientSideFetch(
			"/auditlogs/",
			{
				query,
			},
		);
		console.log(response);

		if (response.total_items===0) {
			auditLogsData.value=undefined;
			totalItems.value=1;

			tableEmptyMessage.value=
				"No logs match the given query. Please refine your query.";
		} else {
			auditLogsData.value=response.results;
			totalItems.value=response.total_items;
			console.log(totalItems.value);

			// Clear an old error/empty message.
			tableEmptyMessage.value="";
		}
	} catch (exception) {
		const error=exception as FetchError;

		auditLogsData.value=undefined;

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
