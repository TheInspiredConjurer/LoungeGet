<template>
	<div class="min-h-screen w-full mx-auto bg-background">
		<section id="blog-hero">
			<BlogHeroSection />
		</section>

		<section id="trending-articles">
			<BlogTrendingReads />
		</section>

		<section id="topics-grid">
			<BlogTopicsGrid />
		</section>

		<section id="two-section-blog-column">
			<div
				class="container px-4 sm:px-6 lg:px-14 mx-auto py-16 md:pt-24 flex flex-col lg:flex-row">
				<BlogStackedBlogCards />
				<BlogSidebar />
			</div>
		</section>

		<section id="editor-picks">
			<BlogEditorsPicks/>
		</section>

		<section id="lougnes-and-airport-stories">
			<BlogFromOurAirportAndLounges/>
		</section>

		<section id="community-stories">
			<BlogCommunityStories/>
		</section>


		<section id="final-cta">
			<BlogFinalCTA/>
		</section>
	</div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
