<template>
	<div class="mt-4">
		<section id="review-stats">
			<UCard>
				<h3
					class="mb-5 text-lg font-semibold text-slate-900 dark:text-white">
					Moderation Overview
				</h3>
				<div
					class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
					<UCard
						:ui="{
							body: 'flex flex-col items-center gap-8 md:gap-10',
						}">
						<div class="flex items-center gap-2">
							<UIcon
								name="i-heroicons-clock"
								class="size-6 text-muted" />
							<h3 class="font-semibold text-muted">
								Pending Reviews
							</h3>
						</div>

						<h1
							class="text-center text-7xl font-bold text-amber-500">
							15
						</h1>

						<h5 class="text-sm text-center">
							Flagged for review
						</h5>
					</UCard>
					<UCard
						:ui="{
							body: 'flex flex-col items-center gap-8 md:gap-10',
						}">
						<div class="flex items-center gap-2">
							<UIcon
								name="tabler:exclamation-circle"
								class="size-6 text-muted" />
							<h3 class="font-semibold text-muted">
								Flagged Reviews
							</h3>
						</div>

						<h1
							class="text-center text-7xl font-bold text-red-600">
							23
						</h1>

						<h5 class="text-sm text-center">
							Flagged By Moderation
						</h5>
					</UCard>
					<UCard
						:ui="{
							body: 'flex flex-col items-center gap-8 md:gap-10',
						}">
						<div class="flex items-center gap-2">
							<UIcon
								name="material-symbols:check"
								class="size-6 text-muted" />
							<h3 class="font-semibold text-muted">
								Approved Today
							</h3>
						</div>

						<h1
							class="text-center text-7xl font-bold text-green-600">
							15
						</h1>

						<h5 class="text-sm text-center">
							Processed successfully
						</h5>
					</UCard>
					<UCard
						:ui="{
							body: 'flex flex-col items-center gap-8 md:gap-10',
						}">
						<div class="flex items-center gap-2">
							<UIcon
								name="material-symbols:cancel"
								class="size-6 text-muted" />
							<h3 class="font-semibold text-muted">
								Rejected Today
							</h3>
						</div>

						<h1
							class="text-center text-7xl font-bold text-rose-500">
							18
						</h1>

						<h5 class="text-sm text-center">
							Not approved
						</h5>
					</UCard>
				</div>
			</UCard>
		</section>

		<section id="reviews-queue">
			<div class="mt-4">
				<UCard>
					<h3
						class="mb-5 text-center md:text-start text-lg font-semibold text-slate-900 dark:text-white">
						Review Queue
					</h3>
					<UPageList class="gap-5">
						<UPageCard
							:ui="{ root: 'w-full' }"
							v-for="(review, index) in reviewQueueData"
							:key="index">
							<div class="hidden md:inline p-4">
								<div class="flex justify-between gap-10">
									<div class="flex flex-col gap-3">
										<div
											class="flex justify-start items-center gap-6">
											<NuxtLink
												to="#"
												class="p-0 text-gray-700 font-semibold dark:text-gray-400 hover:text-info hover:outline-info focus-visible:text-info focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-info focus-visible:bg-info/20 transition-all duration-100 ease-in-out">
												{{ review.reviewerName }}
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
														new Date(review.submittedAt),
													)
												}}
											</p>
										</div>
										<h1 class="pt-5 text-2xl text-justify">
											"{{ review.reviewText }}"
										</h1>
										<div
											class="mt-4 flex items-center gap-4">
											<h3>{{ review.loungeName }}</h3>
											<p class="text-4xl pb-5">.</p>

											<div class="flex items-center">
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
										<UButton
											color="success"
											variant="subtle"
											size="xl"
											leading-icon="material-symbols:check"
											class="justify-center">
											Approve
										</UButton>
										<UButton
											color="error"
											variant="subtle"
											size="xl"
											leading-icon="material-symbols:close"
											class="justify-center">
											Reject
										</UButton>
										<UButton
											color="neutral"
											variant="subtle"
											size="xl"
											leading-icon="i-lucide-eye"
											class="justify-center">
											View
										</UButton>
									</div>
								</div>

								<div class="flex md:hidden gap-4">
									<UButton
										color="success"
										variant="subtle"
										leading-icon="material-symbols:check">
										Approve
									</UButton>
									<UButton
										color="error"
										variant="subtle"
										leading-icon="material-symbols:close">
										Reject
									</UButton>
									<UButton
										color="neutral"
										variant="subtle"
										leading-icon="i-lucide-eye">
										View
									</UButton>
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
												{{ review.reviewerName }}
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
														new Date(review.submittedAt),
													)
												}}
											</p>
										</div>
										<h1
											class="pt-5 text-lg md:text-2xl text-justify">
											"{{ review.reviewText }}"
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
										<UButton
											color="success"
											variant="subtle"
											size="xl"
											leading-icon="material-symbols:check"
											class="justify-center">
											Approve
										</UButton>
										<UButton
											color="error"
											variant="subtle"
											size="xl"
											leading-icon="material-symbols:close"
											class="justify-center">
											Reject
										</UButton>
										<UButton
											color="neutral"
											variant="subtle"
											size="xl"
											leading-icon="i-lucide-eye"
											class="justify-center">
											View
										</UButton>
									</div>
								</div>
							</div>
						</UPageCard>
					</UPageList>

					<div
						class="flex justify-end border-t border-default pt-6 px-4">
						<UPagination
							v-model:page="currentPage"
							color="info"
							active-color="info"
							:items-per-page="itemsPerPage"
							:total="totalItems" />
					</div>
				</UCard>
			</div>
		</section>
	</div>
</template>

<script setup lang="ts">
import { useTimeAgo } from "@vueuse/core";
type ReviewQueueItem = {
	id: number;
	reviewerName: string;
	rating: number; // 1–5
	reviewText: string;
	loungeName: string;
	airportCode: string;
	submittedAt: Date;
	status: "Pending" | "Flagged";
	flagReason?: string;
};

const reviewQueueData: Ref<ReviewQueueItem[]> = ref([
	{
		id: 1,
		reviewerName: "John D.",
		rating: 4,
		reviewText:
			"The lounge was clean and quiet, which I appreciated during my layover. However, the Wi-Fi connection kept dropping and food options were quite limited in the evening.",
		loungeName: "Sky Horizon Lounge",
		airportCode: "JFK",
		submittedAt: new Date(Date.now() - 2 * 60 * 60 * 1000), // 2 hours ago
		status: "Pending",
	},
	{
		id: 2,
		reviewerName: "Anonymous",
		rating: 2,
		reviewText:
			"Very disappointing experience. Staff was rude and the seating area was overcrowded. Would not recommend this lounge to business travelers.",
		loungeName: "CloudNine Lounge",
		airportCode: "LHR",
		submittedAt: new Date(Date.now() - 6 * 60 * 60 * 1000), // 6 hours ago
		status: "Flagged",
		flagReason: "Reported for abusive language",
	},
	{
		id: 3,
		reviewerName: "Sarah M.",
		rating: 5,
		reviewText:
			"Excellent lounge with comfortable seating, great food, and fast Wi-Fi. Showers were clean and well-maintained. Definitely one of the best lounges I have visited.",
		loungeName: "Aurora Premium Lounge",
		airportCode: "DXB",
		submittedAt: new Date(
			Date.now() - 1 * 24 * 60 * 60 * 1000,
		), // 1 day ago
		status: "Pending",
	},
	{
		id: 4,
		reviewerName: "Michael R.",
		rating: 3,
		reviewText:
			"Decent lounge overall, but nothing special. Seating was okay, though it got noisy during peak hours. Food selection could be improved.",
		loungeName: "Executive Retreat",
		airportCode: "SIN",
		submittedAt: new Date(
			Date.now() - 2 * 24 * 60 * 60 * 1000,
		), // 2 days ago
		status: "Pending",
	},
	{
		id: 5,
		reviewerName: "Anonymous",
		rating: 1,
		reviewText:
			"This lounge was terrible. Dirty tables, unhelpful staff, and extremely slow service. Completely ruined my travel experience.",
		loungeName: "Elite Wings Lounge",
		airportCode: "CDG",
		submittedAt: new Date(
			Date.now() - 3 * 24 * 60 * 60 * 1000,
		), // 3 days ago
		status: "Flagged",
		flagReason: "Reported for inappropriate language",
	},
	{
		id: 6,
		reviewerName: "Priya K.",
		rating: 4,
		reviewText:
			"Comfortable seating and a good selection of snacks. The lounge was a bit crowded, but overall a pleasant experience.",
		loungeName: "Silver Leaf Lounge",
		airportCode: "DEL",
		submittedAt: new Date(
			Date.now() - 4 * 24 * 60 * 60 * 1000,
		), // 4 days ago
		status: "Pending",
	},
	{
		id: 7,
		reviewerName: "David L.",
		rating: 2,
		reviewText:
			"Average lounge with poor soundproofing. Loud announcements made it difficult to relax or work.",
		loungeName: "Skyline Business Lounge",
		airportCode: "SFO",
		submittedAt: new Date(
			Date.now() - 5 * 24 * 60 * 60 * 1000,
		), // 5 days ago
		status: "Pending",
	},
	{
		id: 8,
		reviewerName: "Anonymous",
		rating: 1,
		reviewText:
			"Worst lounge experience ever. Nothing matched the description online. Completely misleading.",
		loungeName: "Premium Gate Lounge",
		airportCode: "AMS",
		submittedAt: new Date(
			Date.now() - 6 * 24 * 60 * 60 * 1000,
		), // 6 days ago
		status: "Flagged",
		flagReason: "Reported for misleading or false claims",
	},
]);

function isStarFilled(starIndex: number, rating: number) {
	return starIndex <= rating;
}

const itemsPerPage = 1;
const currentPage = ref(1);

const totalItems = computed(() => reviewQueueData.value.length);

const paginatedReviews = computed(() => {
	const start = (currentPage.value - 1) * itemsPerPage;
	return reviewQueueData.value.slice(start, start + itemsPerPage);
});
</script>

<style scoped></style>
