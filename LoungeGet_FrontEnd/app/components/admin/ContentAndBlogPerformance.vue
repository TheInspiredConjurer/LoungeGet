<template>
	<div class="mt-4">
		<section id="blog-stats">
				<UCard>
					<div>
						<h3
							class="mb-6 text-lg font-semibold text-slate-900 dark:text-white">
							Blog Stats
						</h3>
					</div>
					<div
						class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-4">
						<UCard
							:ui="{
								root: 'divide-y-none text-center ring-slate-400',
								header: 'border-b-0',
								body: 'flex flex-col lg:flex-row justify-center items-center gap-6 border-b-0',
							}">
							<template #header>
								<h3 class="text-2xl font-medium text-wrap">
									Total Posts
								</h3>
							</template>

							<template #default>
								<h1
									class="text-info font-extrabold text-4xl">
									48
								</h1>
								<h2 class="text-success font-bold text-lg">
									+ 4 this month
								</h2>
							</template>

							<template #footer>
								<p class="text-wrap">
									Published articles on LoungeGet
								</p>
							</template>
						</UCard>
						<UCard
							:ui="{
								root: 'divide-y-none text-center ring-slate-400',
								header: 'border-b-0',
								body: 'flex flex-col lg:flex-row justify-center items-center gap-6 border-b-0',
							}">
							<template #header>
								<h3 class="text-2xl font-medium text-wrap">
									Total Views
								</h3>
							</template>

							<template #default>
								<h1
									class="text-info font-extrabold text-4xl">
									128,450
								</h1>
								<h2 class="text-success font-bold text-lg">
									+12.6% vs last month
								</h2>
							</template>

							<template #footer>
								<p class="text-wrap">
									Across all blog articles
								</p>
							</template>
						</UCard>
						<UCard
							:ui="{
								root: 'divide-y-none text-center ring-slate-400',
								header: 'border-b-0',
								body: 'flex flex-col lg:flex-row justify-center items-center gap-6 border-b-0',
							}">
							<template #header>
								<h3 class="text-2xl font-medium text-wrap">
									Avg. Read Time
								</h3>
							</template>

							<template #default>
								<h1
									class="text-info font-extrabold text-4xl">
									4m 32s
								</h1>
							</template>

							<template #footer>
								<p class="text-wrap">Per article</p>
								<p class="text-wrap">
									Above industry average
								</p>
							</template>
						</UCard>
						<UCard
							:ui="{
								root: 'divide-y-none text-center ring-slate-400',
								header: 'border-b-0',
								body: 'flex flex-col lg:flex-row justify-center items-center gap-6 border-b-0',
							}">
							<template #header>
								<h3 class="text-2xl font-medium text-wrap">
									Engagement
								</h3>
							</template>

							<template #default>
								<h1
									class="text-info font-extrabold text-4xl">
									62%
								</h1>
								<h2 class="text-success font-bold text-lg">
									+ 4 this month
								</h2>
							</template>

							<template #footer>
								<p class="text-wrap">
									Scroll depth & interactions
								</p>
							</template>
						</UCard>
						<UCard
							:ui="{
								root: 'divide-y-none text-center ring-slate-400',
								header: 'border-b-0',
								body: 'flex flex-col lg:flex-row justify-center items-center gap-6 border-b-0',
							}">
							<template #header>
								<h3 class="text-2xl font-medium text-wrap">
									Posts This Month
								</h3>
							</template>

							<template #default>
								<h1
									class="text-info font-extrabold text-4xl">
									6
								</h1>
							</template>

							<template #footer>
								<p class="text-wrap">
									New articles published
								</p>
							</template>
						</UCard>
						<UCard
							:ui="{
								root: 'divide-y-none text-center ring-slate-400',
								header: 'border-b-0',
								body: 'flex flex-col lg:flex-row justify-center items-center gap-6 border-b-0',
							}">
							<template #header>
								<h3 class="text-2xl font-medium text-wrap">
									Underperforming Posts
								</h3>
							</template>

							<template #default>
								<h1
									class="text-info font-extrabold text-4xl">
									4
								</h1>
								<h2 class="text-error font-bold text-lg">
									( -2 )
								</h2>
							</template>

							<template #footer>
								<p class="text-wrap">
									Below engagement threshold
								</p>
							</template>
						</UCard>
					</div>
				</UCard>
		</section>
	</div>

	<div class="mt-4">
		<section id="blog-post-performance">
			<div class="bg-default p-4 sm:p-6 rounded-lg">
				<div
					class="w-full flex flex-col lg:flex-row lg:justify-between items-center gap-6 lg:gap-0 mb-6">
					<div
						class="flex flex-col items-center lg:items-start gap-2">
						<h3
							class="text-lg font-semibold text-slate-900 dark:text-white">
							Blog Posts Performance
						</h3>
						<h3 class="text-slate-500 dark:text-gray-400">
							Performance metrics for published blog content
						</h3>
					</div>
					<div
						class="flex flex-col sm:flex-row items-center gap-4">
						<UButton
							variant="subtle"
							color="info"
							icon="i-lucide-eye"
							href="#"
							size="xl"
							class="flex focus-visible:outline-none focus-visible:ring-2 focus-visible:bg-info/20 dark:focus-visible:bg-info/30 dark:focus-visible:text-gray-100 transition-all duration-200 ease-in-out"
							aria-label="View all blog posts">
							View All Posts
						</UButton>
						<UButton
							variant="subtle"
							icon="material-symbols:add-circle-outline"
							href="#"
							size="xl"
							class="flex focus-visible:outline-none bg-amber-200 dark:bg-amber-200/80 hover:bg-amber-300 hover:text-amber-800 text-amber-700 focus-visible:ring-2 focus-visible:ring-amber-500 focus-visible:bg-amber-300 dark:focus-visible:bg-amber-300/30 dark:focus-visible:text-gray-100 transition-all duration-200 ease-in-out"
							aria-label="View all blog posts">
							Create New Post
						</UButton>
					</div>
				</div>

				<UTable
					ref="table"
					v-model:pagination="pagination"
					:data="BlogDetailsData"
					:columns="BlogDetailsDataColumns"
					:pagination-options="{
						getPaginationRowModel: getPaginationRowModel(),
					}"
					class="flex-1"
					:ui="{
						root: 'bg-default ring ring-default divide-y divide-default rounded-lg overflow-x-scroll',
					}" />

				<div
					class="flex justify-end border-t border-default pt-6 px-4">
					<UPagination
						color="info"
						active-color="info"
						:page="
							(table?.tableApi?.getState().pagination
								.pageIndex || 0) + 1
						"
						:items-per-page="
							table?.tableApi?.getState().pagination
								.pageSize
						"
						:total="
							table?.tableApi?.getFilteredRowModel().rows
								.length
						"
						@update:page="
							(p: number) => table?.tableApi?.setPageIndex(p - 1)
						" />
				</div>
			</div>
		</section>
	</div>
</template>

<script setup lang="ts">
import { getPaginationRowModel } from "@tanstack/vue-table";
import type { TableColumn } from "@nuxt/ui";
import { h, resolveComponent } from "vue";
import { useTimeAgo } from "@vueuse/core";

type BlogDetailsType = {
	id: number;
	title: string;
	category: string;
	views: number;
	averageReadTime: string;
	engagement: string;
	published: Date;
	status: "Published" | "Draft" | "Archived";
};

const table = useTemplateRef("table");

const BlogDetailsData: Ref<BlogDetailsType[]> = ref([
	{
		id: 1,
		title: "Best Airport Lounges in Europe (2025 Guide)",
		category: "Lounge Guides",
		views: 18420,
		averageReadTime: "5m 10s",
		engagement: "68%",
		published: new Date(
			Date.now() - 5 * 24 * 60 * 60 * 1000,
		), // 5 days ago
		status: "Published",
	},
	{
		id: 2,
		title: "Top Amenities Travelers Actually Care About",
		category: "Airport Insights",
		views: 12870,
		averageReadTime: "4m 02s",
		engagement: "61%",
		published: new Date(
			Date.now() - 14 * 24 * 60 * 60 * 1000,
		), // 2 weeks ago
		status: "Draft",
	},
	{
		id: 3,
		title: "How Early Should You Reach the Airport?",
		category: "Travel Tips",
		views: 6430,
		averageReadTime: "3m 12s",
		engagement: "49%",
		published: new Date(
			Date.now() - 30 * 24 * 60 * 60 * 1000,
		), // 1 month ago
		status: "Published",
	},
	{
		id: 4,
		title: "Are Paid Airport Lounges Worth It?",
		category: "Lounge Guides",
		views: 2140,
		averageReadTime: "2m 05s",
		engagement: "31%",
		published: new Date(
			Date.now() - 30 * 24 * 60 * 60 * 1000,
		), // 1 month ago
		status: "Archived",
	},
	{
		id: 5,
		title: "Understanding Lounge Access Rules by Airline",
		category: "Industry News",
		views: 980,
		averageReadTime: "2m 48s",
		engagement: "27%",
		published: new Date(
			Date.now() - 90 * 24 * 60 * 60 * 1000,
		), // 3 months ago
		status: "Draft",
	},
	{
		id: 6,
		title: "Upcoming Airport Lounge Trends to Watch",
		category: "Industry News",
		views: 0,
		averageReadTime: "-",
		engagement: "-",
		published: new Date(
			Date.now() - 180 * 24 * 60 * 60 * 1000,
		), // 6 months ago
		status: "Published",
	},
]);

const BlogDetailsDataColumns: TableColumn<BlogDetailsType>[] =
	[
		{
			accessorKey: "id",
			header: "Sl.No.",
			meta: {
				class: {
					th: "text-center",
					td: "font-bold text-center text-xl",
				},
			},
		},
		{
			accessorKey: "title",
			header: "Name",
			meta: {
				class: {
					th: "",
					td: "font-medium text-justify text-wrap text-xl",
				},
			},
		},
		{
			accessorKey: "category",
			header: "Category",
			meta: {
				class: {
					th: "text-center",
					td: "text-center font-medium text-xl",
				},
			},
		},
		{
			accessorKey: "views",
			header: "Views",
			meta: {
				class: {
					th: "text-center",
					td: "text-center font-medium text-xl",
				},
			},
		},
		{
			accessorKey: "averageReadTime",
			header: "Avg. Read Time",
			meta: {
				class: {
					th: "text-center",
					td: "text-center font-medium text-xl",
				},
			},
			cell: ({ row }) => {
				const value = row.getValue(
					"averageReadTime",
				) as string;

				return value
					.replace("m", " min")
					.replace("s", " sec");
			},
		},

		{
			accessorKey: "engagement",
			header: "Engagement",
			meta: {
				class: {
					th: "text-center",
					td: "text-center font-medium text-xl",
				},
			},
		},

		{
			accessorKey: "published",
			header: "Published",
			meta: {
				class: {
					th: "text-center",
					td: "text-center font-medium text-xl",
				},
			},
			cell: ({ row }) => {
				const value = row.getValue("published") as string;

				const timeAgo = useTimeAgo(value);

				return timeAgo.value;
			},
		},

		{
			accessorKey: "status",
			header: "Status",
			meta: {
				class: {
					th: "text-center",
					td: "text-center font-medium text-xl",
				},
			},
			cell: ({ row }) => {
				const value = row.getValue("status") as
					| "Published"
					| "Draft"
					| "Archived";

				switch (value) {
					case "Published":
						return h("span", { class: "inline p-4" }, [
							h(resolveComponent("UBadge"), {
								label: value,
								variant: "subtle",
								color: "success",
								class: "font-bold rounded-full select-none",
							}),
						]);

					case "Draft":
						return h("span", { class: "inline p-4" }, [
							h(resolveComponent("UBadge"), {
								label: value,
								variant: "subtle",
								color: "warning",
								class: "font-bold rounded-full select-none",
							}),
						]);

					case "Archived":
						return h("span", { class: "inline p-4" }, [
							h(resolveComponent("UBadge"), {
								label: value,
								variant: "subtle",
								color: "neutral",
								class: "font-bold rounded-full select-none",
							}),
						]);
				}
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

const pagination = ref({ pageIndex: 0, pageSize: 5 });

const globalFilter = ref("");
</script>

<style scoped></style>
