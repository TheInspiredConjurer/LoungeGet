<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<div class="flex items-center justify-center gap-0 sm:gap-4 mb-8">
			<UIcon
				name="mingcute:user-1-fill"
				class="text-info size-6" />
			<h2 class="font-bold text-2xl">Traveler Diaries</h2>
		</div>
		<div>
			<UPageGrid>
				<UPageCard
					v-for="(story, index) in communityStories" :key="index"
					:ui="{
						container:
							'p-0!',
					}">
					<NuxtLink :to="story.link" class="group p-6 ring-none hover:shadow-xl hover:bg-info/20 hover:outline-info dark:hover:outline-info hover:outline-2 hover:shadow-info/30 dark:hover:shadow-gray-500 focus-visible:outline-3 focus-visible:outline-info-600 focus-visible:bg-info/20 dark:focus-visible:shadow-xl transition-all duration-200 ease-in-out">
						<div class="space-y-5 flex flex-col">
							<div class="flex items-center justify-center md:justify-start gap-4">
								<UAvatar
									:alt="story.user"
									size="md"
									:ui="{
										root: ' bg-radial from-info from-40% to-info/20 to-90%',
										fallback: 'text-white',
									}" />
								<div class="flex flex-col">
									<h3
										class="text-lg font-semibold group-hover:text-info group-focus-visible:text-info transition-all duration-200 ease-in-out">
										{{ story.user }}
									</h3>
									<p class="text-sm text-muted-foreground">
										{{ story.location }}
									</p>
								</div>
							</div>
							<p class="text-sm text-wrap text-muted-foreground text-center sm:text-left">
								{{ story.excerpt }}
							</p>
							<UButton
								label="Read Full Experience"
								trailing-icon="i-lucide-arrow-right"
								variant="ghost"
								color="info"
								:to="story.link"
								target="_blank"
								:aria-label="`Read full experience of ${story.user}`"
								class="self-center sm:self-start sm:ps-0 hover:none group-hover:text-info transition-all duration-200 ease-in-out" />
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
const communityStories: CommunityStoriesType[] = [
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
