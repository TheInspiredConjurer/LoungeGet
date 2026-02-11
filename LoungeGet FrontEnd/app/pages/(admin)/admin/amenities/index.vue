<template>
	<section id="amenities_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{ root: 'min-h-full' }">
				<template #header>
					<div
						class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1
							class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Amenities
						</h1>
						<UButton
							color="info"
							size="xl"
							label="Add Amenity"
							to="/admin/amenities/add-or-edit/"
							leadingIcon="mdi:plus-circle-outline"
							:ui="{
								base: 'justify-center lg:justify-start',
							}" />
					</div>
				</template>

				<template #default>
					<div class="w-full mb-4 flex gap-4">
						<UInput
							color="info"
							v-model="globalFilter"
							placeholder="Search by ICAO, IATA, Name, City, Subd, Country or TimeZone..."
							class="w-full"
							size="xl" />
					</div>
					<UTable
						ref="amenityTable"
						:data="loungeData"
						:columns="LoungeDataColumns"
						v-model:global-filter="globalFilter"
						v-model:pagination="AirportPagination"
						:pagination-options="{
							getPaginationRowModel:
								getPaginationRowModel(),
						}"
						class="flex-1 h-full [&_tbody_tr:hover]:bg-info-500/10 dark:[&_tbody_tr:hover]:bg-info/25 [&_tbody_tr]:transition-colors [&_tbody_tr]:duration-200 ease-in-out" />
				</template>

				<template #footer>
					<div
						class="flex flex-col lg:flex-row items-center lg:items-center justify-between w-full gap-10 lg:gap-0">
						<div
							class="flex items-center gap-2 mt-4 lg:mt-0">
							<USelect
								color="info"
								v-model="PageSize"
								:items="PageSizeOptions"
								:ui="{
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
								}"
								@update:model-value="
									amenityTable?.tableApi.setPageSize(
										PageSize,
									)
								"
								class="w-18" />
							<h3 class="font-medium">per page</h3>
						</div>
						<div>
							<UPagination
								color="info"
								active-color="info"
								:page="
									(amenityTable?.tableApi?.getState()
										.pagination.pageIndex ?? 0) + 1
								"
								:items-per-page="
									amenityTable?.tableApi?.getState()
										.pagination.pageSize
								"
								:total="
									amenityTable?.tableApi?.getFilteredRowModel()
										.rows.length
								"
								@update:page="
									(p) =>
										amenityTable?.tableApi?.setPageIndex(
											p - 1,
										)
								" />
						</div>
					</div>
				</template>
			</UCard>
		</div>
	</section>
</template>

<script setup lang="ts">
import { DUMMY_AMENITY_DATA } from "~~/data/dummy-data";
import type { Ref } from "vue";
import { h, resolveComponent } from "vue";
import {
	getPaginationRowModel,
	type ColumnDef,
} from "@tanstack/vue-table";
useSeoMeta({ title: "Amenities List" });

definePageMeta({
	title: "lounges_list",
	layout: "admin-facing",
	breadcrumb: [
		{ label: "Admin" },
		{ label: "Dashboard", to: "/admin/dashboard/" },
		{ label: "Amenities" },
		{ label: "All Amenities", to: "/admin/amenities/" },
	],
});

type Amenity = {
	id: number;
	name: string;
	airport: { id: number; name: string };
	terminal: { id: number; name: string };
	status: "Active" | "Draft" | "Inactive";
	rating: number;
	reviews: number;
	amenities: { id: number; name: string }[];
	hours: { open: string; close: string };
	createdAt?: string;
	updatedAt?: string;
};

const loungeData: Ref<Lounge[]> = ref<Lounge[]>(
	DUMMY_LOUNGE_DATA as Lounge[],
);

const statusSortMode = ref<"ACTIVE" | "INACTIVE" | "DRAFT">(
	"ACTIVE",
);

const LoungeDataColumns: ColumnDef<Lounge>[] = [
	{
		accessorKey: "id",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "ID",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		meta: {
			class: { th: "pe-10", td: "font-bold text-xl pe-10" },
		},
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
		accessorFn: (row) => row.airport.name,
		id: "airportName",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Airport",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		accessorFn: (row) => row.terminal.name,
		id: "terminalName",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Terminal",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		accessorKey: "rating",
		header: "Rating",
		meta: {
			class: { th: "pe-30", td: "text-xl font-medium" },
		},
	},
	{
		accessorKey: "reviews",
		header: "Reviews",
		meta: { class: { th: "pe-30", td: "text-xl" } },
	},
	{
		accessorKey: "amenities",
		header: "Amenities",
		cell: ({ row }) => {
			const values = row.getValue("amenities") as {
				id: number;
				name: string;
			}[];

			return h(
				"div",
				{ class: "flex flex-wrap gap-2" },
				values.map((i) =>
					h(
						resolveComponent("UBadge"),
						{
							key: i.id,
							class: "capitalize",
							variant: "subtle",
							color: "info",
							size: "xl",
						},
						() => i.name,
					),
				),
			);
		},

		meta: { class: { th: "pe-30", td: "text-xl" } },
	},
	{
		id: "hours",
		accessorFn: (row) =>
			`${row.hours.open} – ${row.hours.close}`,
		header: "Hours",

		meta: { class: { th: "pe-30", td: "text-xl" } },
	},
	{
		accessorKey: "status",
		header: ({ column }) => {
			const icon =
				statusSortMode.value === "ACTIVE"
					? "i-lucide-check-circle"
					: statusSortMode.value === "INACTIVE"
						? "i-lucide-x-circle"
						: "i-lucide-edit";

			return h(
				resolveComponent("UTooltip"),
				{
					text: "Sort priority: Active → Inactive → Draft",
					placement: "top",
					size: "lg",
					arrow: true,
					class: "text:text-lg",
				},
				{
					default: () =>
						h(resolveComponent("UButton"), {
							color: "neutral",
							variant: "ghost",
							label: "Status",
							icon,
							class: "-mx-2.5 capitalize",
							onClick: () => {
								statusSortMode.value =
									statusSortMode.value === "ACTIVE"
										? "INACTIVE"
										: statusSortMode.value === "INACTIVE"
											? "DRAFT"
											: "ACTIVE";

								column.toggleSorting(false);
							},
						}),
				},
			);
		},
		cell: ({ cell }) => {
			const status = cell.getValue() as Lounge["status"];

			const colorMap: Record<
				Lounge["status"],
				"success" | "error" | "neutral"
			> = {
				Active: "success",
				Inactive: "error",
				Draft: "neutral",
			};

			return h(
				resolveComponent("UBadge"),
				{
					class: "capitalize",
					variant: "subtle",
					color: colorMap[status],
					size: "xl",
				},
				() => status,
			);
		},

		sortingFn: (rowA, rowB) => {
			const orderMap =
				statusSortMode.value === "ACTIVE"
					? { Active: 1, Draft: 2, Inactive: 3 }
					: statusSortMode.value === "INACTIVE"
						? { Inactive: 1, Draft: 2, Active: 3 }
						: { Draft: 1, Active: 2, Inactive: 3 };

			return (
				(orderMap[rowA.original.status] ?? 99) -
				(orderMap[rowB.original.status] ?? 99)
			);
		},
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		id: "actions",
		header: "Actions",
		cell: ({ row }) => {
			return h(
				"span",
				{ class: "flex items-center justify-center gap-4" },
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
								row.getValue("id"),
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
							leadingIcon: "dark:group-focus:text-white",
						},
						onClick: () => {
							console.log(
								"Editing row number --> ",
								row.getValue("id"),
							);
						},
					}),
				],
			);
		},
		meta: {
			class: { th: "text-center", td: "text-center gap-2" },
		},
	},
];

const globalFilter = ref("");
const PageSize = ref(5);
const AirportPagination = ref({
	pageIndex: 0,
	pageSize: PageSize.value,
});

const PageSizeOptions = ref([5, 10, 20, 50, 100]);

watch(PageSize, (newSize) => {
	AirportPagination.value.pageSize = newSize;
	AirportPagination.value.pageIndex = 0; // reset to first page (recommended)
});

const amenityTable = useTemplateRef("amenityTable");
</script>

<style lang="scss" scoped></style>
