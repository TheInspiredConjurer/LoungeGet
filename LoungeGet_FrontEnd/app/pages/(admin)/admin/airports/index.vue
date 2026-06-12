<template>
	<section id="airport_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{ root: 'min-h-full' }">
				<template #header>
					<div
						class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1
							class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Airports
						</h1>
						<UButton
							color="info"
							size="xl"
							label="Add Airport"
							to="/admin/airports/add-or-edit/"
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
						ref="AirportTable"
						:data="airportData"
						:columns="AirportDataColumns"
						v-model:global-filter="globalFilter"
						v-model:pagination="AirportPagination"
						:pagination-options="{
							getPaginationRowModel:
								getPaginationRowModel(),
						}"
						class="flex-1 [&_tbody_tr:hover]:bg-info-500/10 dark:[&_tbody_tr:hover]:bg-info/25 [&_tbody_tr]:transition-colors [&_tbody_tr]:duration-200 ease-in-out" />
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
									AirportTable?.tableApi.setPageSize(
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
									(AirportTable?.tableApi?.getState()
										.pagination.pageIndex ?? 0) + 1
								"
								:items-per-page="
									AirportTable?.tableApi?.getState()
										.pagination.pageSize
								"
								:total="
									AirportTable?.tableApi?.getFilteredRowModel()
										.rows.length
								"
								@update:page="
									(p) =>
										AirportTable?.tableApi?.setPageIndex(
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
import { DUMMY_AIRPORT_DATA } from "~~/data/dummy-data";
import type { Ref } from "vue";
import type { TableColumn } from "@nuxt/ui";
import { h, resolveComponent } from "vue";
import { getPaginationRowModel, useVueTable } from "@tanstack/vue-table";
import { LazyAdminConfirmationModal } from "#components";
useSeoMeta({title: "Airports List"});

definePageMeta({
	title: "airports_list",
	layout: "admin-facing",
});

const modal=useOverlay().create(LazyAdminConfirmationModal);
const count=ref(0);
async function open(someID: number, entity: any) {
  const instance = modal.open({
		id: someID,
		model: entity
  })

	const aboutToDelete=await instance.result;
	console.log(aboutToDelete);

	if (aboutToDelete) {
		// logic for deleting

		useToast().add({
			title: `Success!`,
			description: `${entity} Deleted Successfully!`,
      color: 'success',
      id: 'modal-success'
    })
	}
	else {

		useToast().add({
			title: `Dismissed`,
      color: 'info',
      id: 'modal-dismissed'
    })

	}
  // const shouldIncrement = await instance.result

  // if (shouldIncrement) {
  //   count.value++

  //   useToast().add({
  //     title: `Success: ${shouldIncrement}`,
  //     color: 'success',
  //     id: 'modal-success'
  //   })

  //   // Update the count
  //   modal.patch({
  //     id: 1,
	// 		model: "Airport"
  //   })
  //   return
  // }

  // useToast().add({
  //   title: `Dismissed: ${shouldIncrement}`,
  //   color: 'error',
  //   id: 'modal-dismiss'
  // })
};

type Airport = {
	id: number;
	icao: string;
	iata?: string;
	name: string;
	city: string;
	subd: string;
	country: string;
	elevation: number;
	lat: number;
	lon: number;
	tz: string;
	lid: string;
};

const airportData: Ref<Airport[]> = ref<Airport[]>(
	DUMMY_AIRPORT_DATA,
);

const AirportTable = useTemplateRef("AirportTable");

const AirportDataColumns: TableColumn<Airport>[] = [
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
		accessorKey: "icao",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "ICAO",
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
		meta: { class: { th: "pe-15", td: "text-xl pe-15" } },
	},
	{
		accessorKey: "iata",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "IATA",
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

		meta: { class: { th: "pe-15", td: "text-xl pe-15" } },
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
		accessorKey: "city",
		header: "City",
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		accessorKey: "subd",
		header: "Subd",
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		accessorKey: "country",
		header: "Country",
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		accessorKey: "elevation",
		header: "Elevation",
		meta: { class: { th: "pe-30", td: "text-xl" } },
	},
	{
		accessorKey: "lat",
		header: "Latitude",
		meta: { class: { th: "pe-30", td: "text-xl" } },
	},
	{
		accessorKey: "lon",
		header: "Longitude",
		meta: { class: { th: "pe-30", td: "text-xl" } },
	},
	{
		accessorKey: "tz",
		header: "Time Zone",
		meta: { class: { th: "pe-30", td: "text-xl" } },
	},
	{
		accessorKey: "lid",
		header: "LID",
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl" } },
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
							open(row.getValue("id"), row.getValue("name"));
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
</script>

<style lang="scss" scoped></style>
