<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<h2 class="mb-8 font-bold text-2xl text-center sm:text-left">
			From Our Lounges And Airports
		</h2>
		<UTabs
			:items="storyItems"
			:orientation="deviceOrientation"
			class="w-full"
			color="info"
			:ui="{
				root: 'flex-col',
				list: 'w-full lg:w-3/10 self-start',
				content: 'mt-20',
				label: 'text-wrap',
				trigger: 'dark:data-[state=active]:text-white',
			}">
			<template #content="{ item }">
				<div v-if="item.label === 'Airport Stories'">
					<UPageGrid>
						<UPageCard
							v-for="(story, index) in airportStories" :key="index"
							:ui="{
								container:
									'p-0!',
							}">
							<NuxtLink
								:to="story.link"
								class="p-6 text-center sm:text-start group ring-none hover:shadow-xl hover:outline-info dark:hover:outline-info hover:outline-2 hover:shadow-info/30 hover:bg-info/20 dark:hover:shadow-gray-500 focus-visible:bg-info/20 focus-visible:outline-3 focus-visible:outline-info-600 focus-visible:shadow-xl focus-visible:shadow-info/40 dark:focus-visible:shadow-xl dark:focus-visible:shadow-gray-300 transition-all duration-200 ease-in-out">
								<div class="p-0 md:p-6 space-y-10">
									<UBadge
										variant="subtle"
										color="info"
										class="mb-5 group-hover:bg-info/20 group-focus-visible:bg-info/20 transition-all duration-200 ease-in-out"
										>{{ story.airport }}</UBadge
									>
									<div
										class="flex flex-col justify-center mt-3 mb-6">
										<h3
											class="text-lg font-semibold group-hover:text-info group-focus-visible:text-info transition-all duration-200 ease-in-out">
											{{ story.title }}
										</h3>
										<p
											class="text-sm text-muted-foreground">
											{{ story.excerpt }}
										</p>
									</div>
									<UButton
										label="Read More"
										trailing-icon="i-lucide-arrow-right"
										variant="ghost"
										color="info"
										:to="story.link"
										target="_blank"
										aria-label="Read More"
										class="ps-0 group-hover:bg-info/10 group-hover:text-info dark:group-hover:text-gray-200 dark:group-focus-visible:text-gray-200 transition-all duration-200 ease-in-out" />
								</div>
							</NuxtLink>
						</UPageCard>
					</UPageGrid>
				</div>
				<div v-else>
					<UPageGrid>
						<UPageCard
							v-for="(story, index) in loungeStories" :key="index"
							:ui="{
								container:
									'p-0!',
							}">
							<NuxtLink
								:to="story.link"
								class="p-6 text-center sm:text-start group ring-none hover:shadow-xl hover:outline-info dark:hover:outline-info hover:outline-2 hover:shadow-info/30 hover:bg-info/20 dark:hover:shadow-gray-500 focus-visible:bg-info/20 focus-visible:outline-3 focus-visible:outline-info-600 focus-visible:shadow-xl focus-visible:shadow-info/40 dark:focus-visible:shadow-xl dark:focus-visible:shadow-gray-300 transition-all duration-200 ease-in-out">
								<div class="p-6 space-y-10">
									<UBadge
										variant="subtle"
										color="info"
										class="mb-5 group-hover:bg-info/20 transition-all duration-200 ease-in-out"
										>{{ story.lounge }}</UBadge
									>
									<div
										class="flex flex-col justify-center mt-3 mb-6">
										<h3
											class="text-lg font-semibold group-hover:text-info transition-all duration-200 ease-in-out">
											{{ story.title }}
										</h3>
										<p
											class="text-sm text-muted-foreground">
											{{ story.excerpt }}
										</p>
									</div>
									<UButton
										label="Read More"
										trailing-icon="i-lucide-arrow-right"
										variant="ghost"
										color="info"
										:to="story.link"
										target="_blank"
										:aria-label="`Read More about the story ${story.title}`"
										class="ps-0 hover:none group-hover:text-info transition-all duration-200 ease-in-out" />
								</div>
							</NuxtLink>
						</UPageCard>
					</UPageGrid>
				</div>
			</template>
		</UTabs>
	</div>
</template>

<script setup lang="ts">
import type {TabsItem} from "@nuxt/ui";
const isSmallScreen = useMediaQuery('(max-width: 639px)')

const deviceOrientation = computed(() =>
  isSmallScreen.value ? 'vertical' : 'horizontal'
)

type CommonStoriesType = {
	title: string;
	airport?: string;
	lounge?: string;
	excerpt: string;
	link: string;
};

const storyItems: TabsItem[] = [
	{ label: "Airport Stories", icon: "mdi:airplane" },
	{
		label: "Lounge Stories",
		icon: "solar:buildings-2-outline",
	},
];

const airportStories: CommonStoriesType[] = [
	{
		title: "Changi's New Terminal 5: What We Know",
		airport: "Singapore (SIN)",
		excerpt:
			"The mega-project that will redefine airport experiences.",
		link: "#",
	},
	{
		title: "Heathrow's Sustainability Push",
		airport: "London (LHR)",
		excerpt: "How Europe's busiest hub is going green.",
		link: "#",
	},
	{
		title: "Inside LAX's $14 Billion Renovation",
		airport: "Los Angeles (LAX)",
		excerpt:
			"A complete transformation of the iconic airport.",
		link: "#",
	},
];

const loungeStories: CommonStoriesType[] = [
	{
		title: "The Pier First Class: Still #1?",
		lounge: "Cathay Pacific – HKG",
		excerpt: "We revisit the legendary Hong Kong lounge.",
		link: "#",
	},
	{
		title: "Polaris Lounge Expansion Plans",
		lounge: "United – Multiple",
		excerpt: "New locations coming to key US hubs.",
		link: "#",
	},
	{
		title: "Qatar's New Al Safwa Concept",
		lounge: "Qatar Airways – DOH",
		excerpt:
			"Ultra-luxury redefined at Hamad International.",
		link: "#",
	},
];
</script>

<style scoped></style>
