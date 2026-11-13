<template>
	<section id="roles_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{ root: 'min-h-full' }">
				<template #header>
					<div
						class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1
							class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Countries
						</h1>
						<UButton
							color="info"
							size="xl"
							label="Add Role"
							to="/admin/roles/add-or-edit/"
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
							placeholder="Search by Role..."
							class="w-full"
							size="xl" />
					</div>
					<UTable
						ref="roleTable"
						:data="roleData"
						:columns="RoleDataColumns"
						v-model:global-filter="globalFilter"
						v-model:pagination="RolePagination"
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
									roleTable?.tableApi.setPageSize(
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
									(roleTable?.tableApi?.getState()
										.pagination.pageIndex ?? 0) + 1
								"
								:items-per-page="
									roleTable?.tableApi?.getState()
										.pagination.pageSize
								"
								:total="
									roleTable?.tableApi?.getFilteredRowModel()
										.rows.length
								"
								@update:page="
									(p) =>
										roleTable?.tableApi?.setPageIndex(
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
import { DUMMY_ROLE_DATA } from "~~/data/dummy-data";
import type { Ref } from "vue";
import { h, resolveComponent } from "vue";
import {
	getPaginationRowModel,
	type ColumnDef,
} from "@tanstack/vue-table";
useSeoMeta({ title: "Roles List" });

definePageMeta({
	title: "roles_list",
	layout: "admin-facing",
});

type Role = {
	id: number;
	role: string;
	user_count: number;
	createdAt: string;
	updatedAt: string;
};

const roleData: Ref<Role[]> = ref<Role[]>(
	DUMMY_ROLE_DATA as Role[],
);

const RoleDataColumns: ColumnDef<Role>[] = [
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
		accessorKey: "role",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Name",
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
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "user_count",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Users",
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
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "createdAt",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Created",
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
		accessorKey: "updatedAt",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Last Updated",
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
const RolePagination = ref({
	pageIndex: 0,
	pageSize: PageSize.value,
});

const PageSizeOptions = ref([5, 10, 20, 50, 100]);

watch(PageSize, (newSize) => {
	RolePagination.value.pageSize = newSize;
	RolePagination.value.pageIndex = 0; // reset to first page (recommended)
});

const roleTable = useTemplateRef("roleTable");
</script>

<style lang="scss" scoped></style>
