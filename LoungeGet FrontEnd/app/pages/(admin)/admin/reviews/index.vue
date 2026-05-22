<template>
	<section id="reviews_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{ root: 'min-h-full' }">
				<template #header>
					<div
						class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1
							class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Reviews
						</h1>
						<UButton
							color="info"
							size="xl"
							label="View Moderation Queue"
							to="/admin/reviews/moderation-queue/"
							leadingIcon="i-lucide-eye"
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
						ref="reviewsTable"
						:data="reviewsData"
						:columns="ReviewDataColumns"
						v-model:global-filter="globalFilter"
						v-model:pagination="ReviewPagination"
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
									reviewsTable?.tableApi.setPageSize(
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
									(reviewsTable?.tableApi?.getState()
										.pagination.pageIndex ?? 0) + 1
								"
								:items-per-page="
									reviewsTable?.tableApi?.getState()
										.pagination.pageSize
								"
								:total="
									reviewsTable?.tableApi?.getFilteredRowModel()
										.rows.length
								"
								@update:page="
									(p) =>
										reviewsTable?.tableApi?.setPageIndex(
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
import { DUMMY_REVIEWS_DATA } from "~~/data/dummy-data";
import type { Ref } from "vue";
import { h, resolveComponent } from "vue";
import {
	getPaginationRowModel,
	type ColumnDef,
} from "@tanstack/vue-table";
useSeoMeta({ title: "Reviews List" });

definePageMeta({
	title: "reviews_list",
	layout: "admin-facing",
});

type Review = {
	id: number;
	userId: number;
	userName: string;
	userAvatar?: string;

	loungeId: number;
	loungeName: string;

	rating: number;
	title: string;
	description: string;

	status: "PENDING" | "APPROVED" | "REJECTED";
	flagCount: number;

	likes: number;
	dislikes: number;

	createdAt: string;
};

const reviewsData: Ref<Review[]> = ref<Review[]>(
	DUMMY_REVIEWS_DATA as Review[],
);

const reviewStatusSortMode = ref<
	"APPROVED" | "PENDING" | "REJECTED"
>("APPROVED");

const ReviewDataColumns: ColumnDef<Review>[] = [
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
		accessorKey: "title",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Title",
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
		accessorKey: "description",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Description/Text",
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
				td: "font-medium text-xl pe-30 truncate max-w-100",
			},
		},
	},

	{
		accessorKey: "userName",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "User",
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
		accessorKey: "loungeName",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Lounge Name",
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
		accessorKey: "rating",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Rating",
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
			class: { th: "pe-30", td: "text-xl font-medium" },
		},
	},
	{
		accessorKey: "status",
		header: ({ column }) => {
			const icon =
				reviewStatusSortMode.value === "APPROVED"
					? "i-lucide-check-circle"
					: reviewStatusSortMode.value === "REJECTED"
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
								reviewStatusSortMode.value =
									reviewStatusSortMode.value === "APPROVED"
										? "PENDING"
										: reviewStatusSortMode.value ===
											  "PENDING"
											? "PENDING"
											: "APPROVED";

								column.toggleSorting(false);
							},
						}),
				},
			);
		},
		cell: ({ cell }) => {
			const status = cell.getValue() as Review["status"];

			const colorMap: Record<
				Review["status"],
				"success" | "error" | "neutral"
			> = {
				APPROVED: "success",
				REJECTED: "error",
				PENDING: "neutral",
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
				reviewStatusSortMode.value === "APPROVED"
					? { APPROVED: 1, PENDING: 2, REJECTED: 3 }
					: reviewStatusSortMode.value === "REJECTED"
						? { REJECTED: 1, PENDING: 2, APPROVED: 3 }
						: { PENDING: 1, APPROVED: 2, REJECTED: 3 };

			return (
				(orderMap[rowA.original.status] ?? 99) -
				(orderMap[rowB.original.status] ?? 99)
			);
		},
		enableSorting: true,
		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		accessorKey: "flagCount",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Flags",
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
		accessorKey: "likes",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Likes",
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
		accessorKey: "dislikes",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Dislikes",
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
const ReviewPagination = ref({
	pageIndex: 0,
	pageSize: PageSize.value,
});

const PageSizeOptions = ref([5, 10, 20, 50, 100]);

watch(PageSize, (newSize) => {
	ReviewPagination.value.pageSize = newSize;
	ReviewPagination.value.pageIndex = 0; // reset to first page (recommended)
});

const reviewsTable = useTemplateRef("reviewsTable");
</script>

<style lang="scss" scoped></style>
