<template>
	<section id="blogs_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{ root: 'min-h-full' }">
				<template #header>
					<div
						class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1
							class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Blogs
						</h1>
						<UButton
							color="info"
							size="xl"
							label="View Blog Moderation Queue"
							to="/admin/blogs/moderation-queue/"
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
						ref="blogsTable"
						:data="blogsData"
						:columns="BlogDataColumns"
						v-model:global-filter="globalFilter"
						v-model:pagination="BlogPagination"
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
									blogsTable?.tableApi.setPageSize(PageSize)
								"
								class="w-18" />
							<h3 class="font-medium">per page</h3>
						</div>
						<div>
							<UPagination
								color="info"
								active-color="info"
								:page="
									(blogsTable?.tableApi?.getState()
										.pagination.pageIndex ?? 0) + 1
								"
								:items-per-page="
									blogsTable?.tableApi?.getState()
										.pagination.pageSize
								"
								:total="
									blogsTable?.tableApi?.getFilteredRowModel()
										.rows.length
								"
								@update:page="
									(p) =>
										blogsTable?.tableApi?.setPageIndex(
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
import { DUMMY_BLOG_DATA } from "~~/data/dummy-data";
import type { Ref } from "vue";
import { h, resolveComponent } from "vue";
import {
	getPaginationRowModel,
	type ColumnDef,
} from "@tanstack/vue-table";
useSeoMeta({ title: "Blogs List" });

definePageMeta({
	title: "blogs_list",
	layout: "admin-facing",
});

type BlogImage = {
	id: number;
	url: string;
	alt?: string;
	order: number;
	isCover?: boolean;
};

type Blog = {
	id: number;

	title: string;
	slug: string; // good for SEO

	content: string;
	excerpt?: string; // short preview text

	tags: string[];

	images?: BlogImage[];

	author: {
		userId: number;
		username: string;
		avatar?: string;
		role: "USER" | "ADMIN";
	};

	status:
		| "DRAFT"
		| "PUBLISHED"
		| "PENDING_REVIEW"
		| "REJECTED";

	likes: number;
	commentsCount: number;
	views: number;

	createdAt: string;
	updatedAt: string;
	publishedAt?: string;
};

const blogsData: Ref<Blog[]> = ref<Blog[]>(
	DUMMY_BLOG_DATA as Blog[],
);

const blogStatusSortMode = ref<
	"DRAFT" | "PUBLISHED" | "PENDING_REVIEW" | "REJECTED"
>("PUBLISHED");

const BlogDataColumns: ColumnDef<Blog>[] = [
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
		accessorKey: "slug",
		header: "Slug",
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30 truncate max-w-100",
			},
		},
	},

	{
		accessorKey: "content",
		header: "Content",
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30 truncate max-w-100",
			},
		},
	},
	{
		accessorKey: "excerpt",
		header: "Excerpt",
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30 truncate max-w-100",
			},
		},
	},
	{
		accessorKey: "tags",
		header: "Tags",
		cell: ({ row }) => {
			const values = row.getValue("tags") as {
				id: number;
				name: string;
			}[];

			return h(
				"div",
				{ class: "flex flex-wrap gap-2" },
				values.map((i, index) =>
					h(
						resolveComponent("UBadge"),
						{
							key: index,
							class: "capitalize",
							variant: "subtle",
							color: "info",
							size: "xl",
						},
						() => i,
					),
				),
			);
		},

		meta: { class: { th: "pe-90", td: "text-xl" } },
	},

	{
		id: "userName",
		accessorFn: (blog) => {
			return blog.author.username;
		},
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
		accessorKey: "status",

		header: ({ column }) => {
			const SORT_MODES = [
				"PUBLISHED",
				"PENDING_REVIEW",
				"REJECTED",
				"DRAFT",
			] as const;

			const ICON_MAP: Record<Blog["status"], string> = {
				PUBLISHED: "i-lucide-check-circle",
				PENDING_REVIEW: "i-lucide-edit",
				REJECTED: "i-lucide-x-circle",
				DRAFT: "i-lucide-file",
			};

			const icon = ICON_MAP[blogStatusSortMode.value];

			return h(
				resolveComponent("UTooltip"),
				{
					text: "Click to change sort priority",
					placement: "top",
					size: "lg",
					arrow: true,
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
								// 🔥 clean cycling
								const idx = SORT_MODES.indexOf(
									blogStatusSortMode.value,
								);

								blogStatusSortMode.value = SORT_MODES[
									(idx + 1) % SORT_MODES.length
								] as Blog["status"];

								// force table re-sort
								column.clearSorting();
								column.toggleSorting(false);
							},
						}),
				},
			);
		},

		cell: ({ cell }) => {
			const status = cell.getValue() as Blog["status"];

			const COLOR_MAP: Record<
				Blog["status"],
				"success" | "error" | "neutral" | "warning"
			> = {
				PUBLISHED: "success",
				REJECTED: "error",
				DRAFT: "neutral",
				PENDING_REVIEW: "warning",
			};

			return h(
				resolveComponent("UBadge"),
				{
					class: "capitalize",
					variant: "subtle",
					color: COLOR_MAP[status],
					size: "xl",
				},
				() => status.replace("_", " "),
			);
		},

		sortingFn: (rowA, rowB) => {
			const ORDER_MAPS: Record<
				Blog["status"],
				Record<Blog["status"], number>
			> = {
				PUBLISHED: {
					PUBLISHED: 1,
					PENDING_REVIEW: 2,
					REJECTED: 3,
					DRAFT: 4,
				},
				PENDING_REVIEW: {
					PENDING_REVIEW: 1,
					PUBLISHED: 2,
					REJECTED: 3,
					DRAFT: 4,
				},
				REJECTED: {
					REJECTED: 1,
					PENDING_REVIEW: 2,
					PUBLISHED: 3,
					DRAFT: 4,
				},
				DRAFT: {
					DRAFT: 1,
					PENDING_REVIEW: 2,
					PUBLISHED: 3,
					REJECTED: 4,
				},
			};

			const orderMap = ORDER_MAPS[blogStatusSortMode.value];

			return (
				orderMap[rowA.original.status] -
				orderMap[rowB.original.status]
			);
		},

		enableSorting: true,

		meta: { class: { th: "pe-30", td: "text-xl pe-30" } },
	},
	{
		accessorKey: "views",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Views",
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
		accessorKey: "commentsCount",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Comments",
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
		cell: ({ row }) => {
			return h(
				"span",
				{},
				useTimeAgo(new Date(row.getValue("createdAt")))
					.value,
			);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "updatedAt",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Updated",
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
		cell: ({ row }) => {
			return h(
				"span",
				{},
				useTimeAgo(new Date(row.getValue("updatedAt")))
					.value,
			);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},

	{
		accessorKey: "publishedAt",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Published",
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
		cell: ({ row, cell }) => {
			const status = row.original.status as Blog["status"];
			const value = cell.getValue() as string | undefined;

			if (status !== "PUBLISHED") {
				return h("span", { class: "text-gray-400" }, "—");
			}

			if (!value) {
				return h("span", { class: "text-gray-400" }, "N/A");
			}

			return h(
				"span",
				{},
				new Date(value).toLocaleDateString(),
			);
		},
		sortingFn: (a, b) => {
			const aDate = a.getValue("publishedAt")
				? new Date(a.getValue("publishedAt")).getTime()
				: 0;

			const bDate = b.getValue("publishedAt")
				? new Date(b.getValue("publishedAt")).getTime()
				: 0;

			return aDate - bDate;
		},

		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl text-center pe-30",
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
const BlogPagination = ref({
	pageIndex: 0,
	pageSize: PageSize.value,
});

const PageSizeOptions = ref([5, 10, 20, 50, 100]);

watch(PageSize, (newSize) => {
	BlogPagination.value.pageSize = newSize;
	BlogPagination.value.pageIndex = 0; // reset to first page (recommended)
});

const blogsTable = useTemplateRef("blogsTable");
</script>

<style lang="scss" scoped></style>
