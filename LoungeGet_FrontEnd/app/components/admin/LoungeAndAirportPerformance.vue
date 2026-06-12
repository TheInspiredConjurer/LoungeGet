<template>
	<div class="flex flex-wrap gap-4 mt-4">
		<UCard :ui="{ root: 'flex-auto xl:flex-1' }">
			<template #header>
				<div class="my-4">
					<h3
						class="text-lg font-semibold text-slate-900 dark:text-white">
						Top-Performing Lounges
					</h3>
					<p
						class="text-sm text-slate-500 dark:text-slate-400">
						Highest rated lounges across all airports
					</p>
				</div>
			</template>
			<template #default>
				<UTable
					:data="TopPerformingLoungesData"
					:columns="TopPerformingLoungeDataColumns" />
			</template>
		</UCard>
		<UCard :ui="{ root: 'flex-auto xl:flex-1' }">
			<template #header>
				<div class="my-4">
					<h3
						class="text-lg font-semibold text-slate-900 dark:text-white">
						Underperforming Lounges
					</h3>
					<p
						class="text-sm text-slate-500 dark:text-slate-400">
						Lounges requiring attention or improvement
					</p>
				</div>
			</template>
			<template #default>
				<UTable
					:data="UnderPerformingLoungesData"
					:columns="UnderPerformingLoungeDataColumns" />
			</template>
		</UCard>
	</div>
</template>

<script setup lang="ts">
import type { TableColumn } from "@nuxt/ui";
import { h, resolveComponent } from "vue";

type PerformanceType = {
	id: number;
	name: string;
	airport: string;
	rating: number;
	reviews: number;
	amenities?: number;
	issues?: string;
};

const TopPerformingLoungesData = ref<PerformanceType[]>([
	{
		id: 1,
		name: "Plaza Premium Lounge",
		airport: "SIN",
		rating: 4.8,
		reviews: 312,
		amenities: 18,
	},
	{
		id: 2,
		name: "Emirates Business Lounge",
		airport: "DXB",
		rating: 4.7,
		reviews: 421,
		amenities: 22,
	},
	{
		id: 3,
		name: "Centurion Lounge",
		airport: "JFK",
		rating: 4.6,
		reviews: 389,
		amenities: 20,
	},
]);

const TopPerformingLoungeDataColumns: TableColumn<PerformanceType>[] =
	[
		{
			accessorKey: "id",
			header: "Sl.No.",
			meta: {
				class: { td: "font-bold text-center text-xl" },
			},
		},
		{
			accessorKey: "name",
			header: "Name",
			meta: { class: { td: "font-medium text-xl" } },
		},
		{
			accessorKey: "airport",
			header: "Airport",
			meta: { class: { td: "text-center text-xl" } },
		},
		{
			accessorKey: "rating",
			header: "Rating",
			meta: {
				class: { td: "text-center text-xl select-none" },
			},
		},
		{
			accessorKey: "reviews",
			header: "Reviews",
			meta: {
				class: { td: "text-center text-xl select-none" },
			},
		},

		{
			id: "actions",
			header: "Actions",
			cell: ({ row }) => {
				return h(
					"span",
					{
						class: "flex items-center justify-center gap-4",
					},
					[
						h(resolveComponent("UButton"), {
							type: "button",
							icon: "i-lucide-eye",
							variant: "subtle",
							color: "info",
							ui: {
								base: "cursor-pointer group focus-visible:bg-info-200 dark:focus-visible:bg-info/60",
								leadingIcon: "dark:group-focus:text-white",
							},
							onClick: () => {
								console.log(
									"Viewing row number --> ",
									row.getValue("id"),
								);
							},
						}),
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
			meta: { class: { td: "text-center gap-2" } },
		},
	];

const UnderPerformingLoungesData = ref<PerformanceType[]>([
	{
		id: 1,
		name: "Sky Comfort Lounge",
		airport: "LHR",
		rating: 3.2,
		reviews: 64,
		issues: "Cleanliness, Seating",
	},
	{
		id: 2,
		name: "Aero Rest Lounge",
		airport: "DEL",
		rating: 3.0,
		reviews: 41,
		issues: "Food Quality",
	},
	{
		id: 3,
		name: "Traveler’s Hub",
		airport: "CDG",
		rating: 2.8,
		reviews: 58,
		issues: "Crowding, Wi-Fi",
	},
]);

const UnderPerformingLoungeDataColumns: TableColumn<PerformanceType>[] =
	[
		{
			accessorKey: "id",
			header: "Sl.No.",
			meta: {
				class: { td: "font-bold text-center text-xl" },
			},
		},
		{
			accessorKey: "name",
			header: "Name",
			meta: { class: { td: "font-medium text-xl" } },
		},
		{
			accessorKey: "airport",
			header: "Airport",
			meta: { class: { td: "text-center text-xl" } },
		},
		{
			accessorKey: "rating",
			header: "Rating",
			meta: {
				class: { td: "text-center text-xl select-none" },
			},
		},
		{
			accessorKey: "reviews",
			header: "Reviews",
			meta: {
				class: { td: "text-center text-xl select-none" },
			},
		},
		{
			accessorKey: "issues",
			header: "Issues",
			meta: {
				class: {
					td: "text-sm select-none whitespace-pre-wrap",
				},
			},
		},
		{
			id: "actions",
			header: "Actions",
			cell: ({ row }) => {
				return h(
					"span",
					{
						class: "flex items-center justify-center gap-4",
					},
					[
						h(resolveComponent("UButton"), {
							type: "button",
							icon: "i-lucide-eye",
							variant: "subtle",
							color: "info",
							ui: {
								base: "cursor-pointer group focus-visible:bg-info-200 dark:focus-visible:bg-info/60",
								leadingIcon: "dark:group-focus:text-white",
							},
							onClick: () => {
								console.log(
									"Viewing row number --> ",
									row.getValue("id"),
								);
							},
						}),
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
			meta: { class: { td: "text-center gap-2" } },
		},
	];
</script>

<style scoped></style>
