<template>
	<section id="blog_moderation_queue">
		<div
			class="bg-elevated text-elevated rounded-lg overflow-hidden p-4">
			<h1
				class="text-center font-semibold text-gray-900 dark:text-gray-200 truncate text-sm sm:text-5xl">
				Moderation Overview
			</h1>

			<div class="my-5">
				<UFieldGroup
					class="w-full gap-2 sm:gap-10 justify-center flex-col sm:flex-row">
					<UButton
						color="neutral"
						variant="solid"
						label="Pending"
						type="button"
						size="xl"
						@click="ActiveTabSwitcher('PENDING_REVIEW')"
						class="text-2xl w-full justify-center cursor-pointer rounded">
						<template #trailing>
							<UAvatar
								:text="PENDING_BLOGS.length.toString()"
								size="sm"
								:ui="{
									fallback:
										'text-black dark:text-gray-50 font-bold ',
								}" />
						</template>
					</UButton>
					<UButton
						color="error"
						variant="solid"
						label="Flagged"
						type="button"
						size="xl"
						@click="ActiveTabSwitcher('REJECTED')"
						class="text-2xl w-full justify-center cursor-pointer rounded">
						<template #trailing>
							<UAvatar
								:text="REJECTED_BLOGS.length.toString()"
								size="sm"
								:ui="{
									fallback:
										'text-black dark:text-gray-50 font-bold ',
								}" />
						</template>
					</UButton>
					<UButton
						color="success"
						variant="solid"
						label="Reviewed"
						type="button"
						size="xl"
						@click="ActiveTabSwitcher('PUBLISHED')"
						class="text-2xl w-full justify-center cursor-pointer rounded">
						<template #trailing>
							<UAvatar
								:text="PUBLISHED_BLOGS.length.toString()"
								size="sm"
								:ui="{
									fallback:
										'text-black dark:text-gray-50 font-bold ',
								}" />
						</template>
					</UButton>
				</UFieldGroup>
			</div>

			<div class="my-5">
				<UPageList divide>
					<UPageCard
						:ui="{ root: `w-full ${cardBackgroundColor}` }"
						v-for="(blog, index) in currentBlogs"
						:key="blog.id">
						<div class="hidden md:inline p-4">
							<div class="flex justify-between gap-10">
								<div class="flex flex-col gap-3">
									<div
										class="flex justify-start items-center gap-6">
										<NuxtLink
											to="#"
											class="p-0 text-gray-700 font-semibold dark:text-gray-400 hover:text-info hover:outline-info focus-visible:text-info focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-info focus-visible:bg-info/20 transition-all duration-100 ease-in-out">
											{{ blog.author.username }}
										</NuxtLink>
										<div class="flex items-center">
											<div
												aria-label="Rating: 4 out of 5"
												role="img"
												class="space-x-1"></div>
										</div>
										<p
											class="text-gray-700 font-normal dark:text-gray-400">
											Last Updated:
											{{
												useTimeAgo(new Date(blog.updatedAt))
											}}
										</p>
										<UBadge
											:color="activeStatusUI.color"
											variant="soft"
											:label="activeStatusUI.label" />
									</div>
									<h2 class="pt-2 font-bold text-xl text-justify underline">
										{{ blog.title }}
									</h2>
									<p class=" text-md text-justify">{{ blog.excerpt }}</p>

										<p class="pt-2 font-medium text-justify">
										{{ blog.content }}
									</p>
								</div>

								<div
									class="flex flex-col justify-center gap-4">
									<UButton
										v-for="btn in currentActions"
										:key="btn.action"
										:color="btn.color"
										variant="subtle"
										size="xl"
										:leading-icon="btn.icon"
										class="justify-center"
										@click="handleAction(btn.action, blog)">
										{{ btn.label }}
									</UButton>
								</div>
							</div>
						</div>
						<div class="md:hidden p-4">
							<div
								class="flex flex-col md:justify-between gap-10">
								<div
									class="flex flex-col items-center gap-3">
									<div
										class="flex flex-col md:flex-row md:justify-start items-center md:items-start gap-1 md:gap-6">
										<NuxtLink
											to="#"
											class="p-0 text-gray-700 font-semibold dark:text-gray-400 hover:text-info hover:outline-info focus-visible:text-info focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-info focus-visible:bg-info/20 transition-all duration-100 ease-in-out">
											{{ blog.author.username }}
										</NuxtLink>
										<div class="flex items-center">
											<div
												aria-label="Rating: 4 out of 5"
												role="img"
												class="space-x-1"></div>
										</div>
										<p
											class="text-gray-700 font-normal dark:text-gray-400 mb-2">
											{{
												useTimeAgo(new Date(blog.createdAt))
											}}
										</p>
										<UBadge
											:color="activeStatusUI.color"
											variant="soft"
											:label="activeStatusUI.label" />
									</div>
									<h1 class="pt-2 font-bold text-justify">
										"{{ blog.title }}"
									</h1>

									<div
										class="mt-4 flex flex-col md:flex-row items-center gap-0 md:gap-4">
										<p
											class="hidden md:inline md:text-4xl pb-0 md:pb-5">
											.
										</p>

										<div
											class="flex items-center me-5 md:me-0">
											<UIcon
												name="material-symbols:arrow-drop-up"
												class="size-8 text-red-600" />
											<p class="text-red-600">
												Abusive language
											</p>
										</div>
									</div>
								</div>

								<div
									class="flex flex-col justify-between gap-4">
									<div
										class="flex flex-col justify-center gap-4">
										<UButton
											v-for="btn in currentActions"
											:key="btn.action"
											:color="btn.color"
											variant="subtle"
											size="xl"
											:leading-icon="btn.icon"
											class="justify-center"
											@click="
												handleAction(btn.action, blog)
											">
											{{ btn.label }}
										</UButton>
									</div>
								</div>
							</div>
						</div>
					</UPageCard>
				</UPageList>
			</div>

			<Transition name="fade" mode="out-in">
				<div
					class="flex justify-end border-t border-default pt-6 px-4">
					<UPagination
						:page="currentPage"
						:total="totalPages"
						:items-per-page="currentySelectedItemsPerPage"
						color="info"
						variant="subtle"
						active-color="info" />
				</div>
			</Transition>
		</div>
	</section>
</template>

<script setup lang="ts">
import { DUMMY_BLOG_DATA } from "~~/data/dummy-data";

type Blog = {
	id: number;
	title: string;
	slug: string;
	content: string;
	excerpt: string;
	tags: string[];
	images: {
		id: number;
		url: string;
		alt: string;
		order: number;
		isCover: boolean;
	}[];
	author: {
		userId: number;
		username: string;
		role: string;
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
};

definePageMeta({
	layout: "admin-facing",
	title: "blogs_moderation_list",
});
useSeoMeta({ title: "Blogs Moderation Queue" });

function isStarFilled(starIndex: number, rating: number) {
	return starIndex <= rating;
}

const activeTab: Ref<
	"DRAFT" | "PUBLISHED" | "PENDING_REVIEW" | "REJECTED"
> = ref("PENDING_REVIEW");

const isSwitchingTab: Ref<boolean> = ref(false);

const DRAFT_BLOGS: Blog[] = DUMMY_BLOG_DATA.filter(
	(i): i is Blog => i.status === "DRAFT",
);

const PENDING_BLOGS: Blog[] = DUMMY_BLOG_DATA.filter(
	(i): i is Blog => i.status === "PENDING_REVIEW",
);
const PUBLISHED_BLOGS: Blog[] = DUMMY_BLOG_DATA.filter(
	(i): i is Blog => i.status === "PUBLISHED",
);
const REJECTED_BLOGS: Blog[] = DUMMY_BLOG_DATA.filter(
	(i): i is Blog => i.status === "REJECTED",
);

const currentBlogs = computed<Blog[]>(() => {
	switch (activeTab.value) {
		case "DRAFT":
			return DRAFT_BLOGS;
		case "PENDING_REVIEW":
			return PENDING_BLOGS;
		case "PUBLISHED":
			return PUBLISHED_BLOGS;
		case "REJECTED":
			return REJECTED_BLOGS;
		default:
			return [];
	}
});

const STATUS_UI = {
	DRAFT: { color: "neutral", label: "Draft" },
	PENDING_REVIEW: {
		color: "warning",
		label: "Pending Review",
	},
	PUBLISHED: { color: "success", label: "Reviewed" },
	REJECTED: { color: "error", label: "Flagged" },
} as const;

const activeStatusUI = computed(
	() => STATUS_UI[activeTab.value],
);

const cardBackgroundColor = computed(() => {
	switch (activeTab.value) {
		case "DRAFT":
			return "bg-gray-200/40 dark:bg-gray-900";
			break;

		case "PENDING_REVIEW":
			return "bg-gray-200/40 dark:bg-gray-900";
			break;

		case "PUBLISHED":
			return "bg-green-200/15";
			break;

		case "REJECTED":
			return "bg-red-200/15 dark:bg-red-900/15";
			break;

		default:
			return "";
	}
});

type ModerationAction = {
	label: string;
	color: "success" | "error" | "neutral" | "info";
	icon: string;
	action: string;
};

const ACTIONS_BY_TAB: Record<
	"DRAFT" | "PENDING_REVIEW" | "PUBLISHED" | "REJECTED",
	ModerationAction[]
> = {
	DRAFT: [
		{
			label: "Reapprove",
			color: "success",
			icon: "material-symbols:check",
			action: "reapprove",
		},
	],

	PENDING_REVIEW: [
		{
			label: "Approve",
			color: "success",
			icon: "material-symbols:check",
			action: "approve",
		},
		{
			label: "Reject",
			color: "error",
			icon: "material-symbols:close",
			action: "reject",
		},
	],

	REJECTED: [
		{
			label: "Reapprove",
			color: "success",
			icon: "material-symbols:check",
			action: "reapprove",
		},
	],

	PUBLISHED: [
		{
			label: "View Details",
			color: "neutral",
			icon: "material-symbols:visibility",
			action: "view",
		},
	],
};

const handleAction = (action: string, review: Blog) => {
	switch (action) {
		case "approve":
			// approve logic
			break;

		case "reject":
			// reject logic
			break;

		case "reapprove":
			// restore review logic
			break;

		case "view":
			// open modal / drawer
			break;
	}
};

const currentActions = computed(() => {
	return ACTIONS_BY_TAB[activeTab.value];
});

const ActiveTabSwitcher = (
	label:
		| "DRAFT"
		| "PENDING_REVIEW"
		| "PUBLISHED"
		| "REJECTED",
) => {
	if (activeTab.value === label) return;

	isSwitchingTab.value = true;

	setTimeout(() => {
		activeTab.value = label;
		isSwitchingTab.value = false;
	}, 50);
};
const itemsPerPageDropdownOptions: Ref<number[]> = ref([
	5, 10, 25, 50,
]);
const currentySelectedItemsPerPage: Ref<number> = ref(
	itemsPerPageDropdownOptions.value[0] ?? 5,
);
const totalPages: Ref<number> = ref(100);
const currentPage: Ref<number> = ref(2);

const emit = defineEmits<{ close: [boolean] }>();
</script>

<style scoped></style>
