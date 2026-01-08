<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<div class="flex items-center gap-4 mb-8">
			<UIcon
				name="mingcute:user-1-fill"
				class="text-info size-6" />
			<h2 class="font-bold text-2xl">Traveler Diaries</h2>
		</div>
		<div>
			<UPageGrid>
				<UPageCard
					v-for="(story, index) in communityStories"
					:ui="{
						container:
							'p-0! hover:bg-info/5 hover:shadow-xl dark:hover:shadow-info-400/20 transition-all duration-200 ease-in-out',
					}">
					<NuxtLink :to="story.link" class="group p-6">
						<div class="space-y-5">
							<div class="flex items-center gap-4">
								<UAvatar
									:alt="story.user"
									size="md"
									:ui="{
										root: ' bg-radial from-info from-40% to-info/20 to-90%',
										fallback: 'text-white',
									}" />
								<div class="flex flex-col">
									<h3
										class="text-lg font-semibold group-hover:text-info transition-all duration-200 ease-in-out">
										{{ story.user }}
									</h3>
									<p class="text-sm text-muted-foreground">
										{{ story.location }}
									</p>
								</div>
							</div>
							<p class="text-sm text-wrap text-muted-foreground">
								{{ story.excerpt }}
							</p>
							<UButton
								label="Read Full Experience"
								trailing-icon="i-lucide-arrow-right"
								variant="ghost"
								color="info"
								:to="story.link"
								target="_blank"
								aria-label="Read Full Experience"
								class="ps-0 hover:none group-hover:text-info transition-all duration-200 ease-in-out" />
						</div>
					</NuxtLink>
				</UPageCard>
			</UPageGrid>
		</div>
	</div>
</template>

<script setup lang="ts">
type CommunityStoriesType = {
	id: number;
	user: string;
	location: string;
	excerpt: string;
	link: string;
};
const communityStories: Array<CommunityStoriesType> = [
	{
		id: 1,
		user: "Alex M.",
		location: "Tokyo Narita",
		excerpt:
			"My 12-hour layover turned into the best day of my trip...",
		link: "#",
	},
	{
		id: 2,
		user: "Priya S.",
		location: "Dubai DXB",
		excerpt:
			"The spa treatment at the Emirates lounge was incredible...",
		link: "#",
	},
	{
		id: 3,
		user: "Marco R.",
		location: "Singapore Changi",
		excerpt:
			"Sleeping in the butterfly garden was surreal...",
		link: "#",
	},
	{
		id: 4,
		user: "Lisa K.",
		location: "Doha Hamad",
		excerpt:
			"The Al Mourjan buffet exceeded all expectations...",
		link: "#",
	},
];
</script>

<style scoped></style>
