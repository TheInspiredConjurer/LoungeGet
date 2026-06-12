<template>
	<div class="min-h-screen w-full mx-auto bg-background">
		<section id="reviews-hero">
			<ReviewReviewsHero />
		</section>

		<section id="reviews-quick-search">
			<ReviewQuickReviewSearch />
		</section>

		<section id="trending-reviews">
			<ClientOnly>
				<ReviewTrendingReviews />
			</ClientOnly>
		</section>

		<section id="top-rated-lounges">
			<ClientOnly>
				<ReviewTopRatedLounges />
			</ClientOnly>
		</section>

		<section id="two-section-review-column">
			<div
				class="container px-4 sm:px-6 lg:px-14 mx-auto py-16 md:py-24 mb-20 flex flex-col lg:flex-row">
				<ReviewStackedReviewCards />
				<ReviewSidebar />
			</div>
		</section>

		<section id="community-picks">
			<ReviewCoommunityPicks />
		</section>

		<section id="reviews-final-cta">
			<ReviewFinalCTA />
		</section>
	</div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
