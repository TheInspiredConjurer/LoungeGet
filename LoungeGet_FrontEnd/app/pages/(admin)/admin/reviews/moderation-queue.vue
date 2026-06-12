<template>
	<section id="review_moderation_queue">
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
						@click="ActiveTabSwitcher('PENDING')"
						class="text-2xl w-full justify-center cursor-pointer rounded">
						<template #trailing>
							<UAvatar
								:text="PENDING_REVIEWS.length.toString()"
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
								:text="REJECTED_REVIEWS.length.toString()"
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
						@click="ActiveTabSwitcher('APPROVED')"
						class="text-2xl w-full justify-center cursor-pointer rounded">
						<template #trailing>
							<UAvatar
								:text="APPROVED_REVIEWS.length.toString()"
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
						v-for="(review, index) in currentReviews"
						:key="review.id">
						<div class="hidden md:inline p-4">
							<div class="flex justify-between gap-10">
								<div class="flex flex-col gap-3">
									<div
										class="flex justify-start items-center gap-6">
										<NuxtLink
											to="#"
											class="p-0 text-gray-700 font-semibold dark:text-gray-400 hover:text-info hover:outline-info focus-visible:text-info focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-info focus-visible:bg-info/20 transition-all duration-100 ease-in-out">
											{{ review.userName }}
										</NuxtLink>
										<div class="flex items-center">
											<div
												aria-label="Rating: 4 out of 5"
												role="img"
												class="space-x-1">
												<UIcon
													v-for="star in 5"
													:key="star"
													name="i-heroicons-star-solid"
													:class="[
														'size-4',
														isStarFilled(
															star,
															review.rating,
														)
															? 'text-amber-400'
															: 'text-slate-300 dark:text-slate-600',
													]" />
											</div>
										</div>
										<p
											class="text-gray-700 font-normal dark:text-gray-400">
											{{
												useTimeAgo(
													new Date(review.createdAt),
												)
											}}
										</p>
										<UBadge
											:color="activeStatusUI.color"
											variant="soft"
											:label="activeStatusUI.label" />
									</div>
									<h1 class="pt-2 font-bold text-justify">
										"{{ review.title }}"
									</h1>
									<h1 class="pt-3 text-2xl text-justify">
										{{ review.description }}
									</h1>
									<h3 class="mt-4">
										{{ review.loungeName }}
									</h3>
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
										@click="
											handleAction(btn.action, review)
										">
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
											{{ review.userName }}
										</NuxtLink>
										<div class="flex items-center">
											<div
												aria-label="Rating: 4 out of 5"
												role="img"
												class="space-x-1">
												<UIcon
													v-for="star in 5"
													:key="star"
													name="i-heroicons-star-solid"
													:class="[
														'size-4',
														isStarFilled(
															star,
															review.rating,
														)
															? 'text-amber-400'
															: 'text-slate-300 dark:text-slate-600',
													]" />
											</div>
										</div>
										<p
											class="text-gray-700 font-normal dark:text-gray-400 mb-2">
											{{
												useTimeAgo(
													new Date(review.createdAt),
												)
											}}
										</p>
										<UBadge
											:color="activeStatusUI.color"
											variant="soft"
											:label="activeStatusUI.label" />
									</div>
									<h1 class="pt-2 font-bold text-justify">
										"{{ review.title }}"
									</h1>
									<h1
										class="pt-2 text-lg md:text-2xl text-justify">
										"{{ review.description }}"
									</h1>
									<div
										class="mt-4 flex flex-col md:flex-row items-center gap-0 md:gap-4">
										<h3>{{ review.loungeName }}</h3>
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
												handleAction(btn.action, review)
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
import { DUMMY_REVIEWS_DATA } from "~~/data/dummy-data";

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

definePageMeta({
	layout: "admin-facing",
	title: "reviews_moderation_list",
});
useSeoMeta({ title: "Reviews Moderation Queue" });

function isStarFilled(starIndex: number, rating: number) {
	return starIndex <= rating;
}

const activeTab: Ref<"PENDING" | "APPROVED" | "REJECTED"> =
	ref("PENDING");

const isSwitchingTab: Ref<boolean> = ref(false);

const PENDING_REVIEWS: Review[] = DUMMY_REVIEWS_DATA.filter(
	(i): i is Review => i.status === "PENDING",
);
const APPROVED_REVIEWS: Review[] =
	DUMMY_REVIEWS_DATA.filter(
		(i): i is Review => i.status === "APPROVED",
	);
const REJECTED_REVIEWS: Review[] =
	DUMMY_REVIEWS_DATA.filter(
		(i): i is Review => i.status === "REJECTED",
	);

const currentReviews = computed<Review[]>(() => {
	switch (activeTab.value) {
		case "PENDING":
			return PENDING_REVIEWS;
		case "APPROVED":
			return APPROVED_REVIEWS;
		case "REJECTED":
			return REJECTED_REVIEWS;
		default:
			return [];
	}
});

const STATUS_UI = {
	PENDING: { color: "neutral", label: "Pending" },
	APPROVED: { color: "success", label: "Reviewed" },
	REJECTED: { color: "error", label: "Flagged" },
} as const;

const activeStatusUI = computed(
	() => STATUS_UI[activeTab.value],
);

const cardBackgroundColor = computed(() => {
	switch (activeTab.value) {
		case "PENDING":
			return "bg-gray-200/40 dark:bg-gray-900";
			break;
		case "APPROVED":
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
	"PENDING" | "APPROVED" | "REJECTED",
	ModerationAction[]
> = {
	PENDING: [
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

	APPROVED: [
		{
			label: "View Details",
			color: "neutral",
			icon: "material-symbols:visibility",
			action: "view",
		},
	],
};

const handleAction = (action: string, review: Review) => {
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
	label: "PENDING" | "APPROVED" | "REJECTED",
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
