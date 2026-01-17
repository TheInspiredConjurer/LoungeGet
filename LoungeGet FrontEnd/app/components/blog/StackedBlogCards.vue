<template>
	<section
		id="stacked-blog-cards"
		class="w-full lg:w-13/20 flex flex-col">
		<h1 class="text-2xl font-bold mb-6 text-center lg:text-start">Latest Articles</h1>
		<UPageList class="space-y-20 sm:space-y-15 lg:space-y-4">
			<template
				v-for="article in latestArticles"
				:key="article.id">
				<NuxtLink
					:to="article.link"
					class="group hover:outline-2 hover:outline-info-600 dark:hover:outline-info-600 focus-visible:outline-3 focus-visible:outline-info-600 transition-all duration-200 ease-in-out">
					<UPageCard
						orientation="horizontal"
						:ui="{
							root: 'rounded-xl overflow-hidden group-hover:bg-info/10 group-focus-visible:bg-info/10 transition-all duration-200 ease-in-out',
							container: 'p-0!',
							wrapper:
								'h-full p-4 items-center justify-center order-last',
							body: 'space-y-20',
						}"
						reverse>
						<NuxtImg
							:src="article.thumbnail"
							:alt="article.title"
							class="size-full object-cover group-hover:scale-105 transition-transform duration-500 ease-in-out" />
						<template #body>
							<div>
								<UBadge color="info" class="mb-5">
									{{ article.category }}
								</UBadge>
								<h3
									class="text-lg font-semibold group-hover:text-info group-focus-visible:text-info transition-colors duration-200 ease-in-out mb-2">
									{{ article.title }}
								</h3>
								<p
									class="text-muted-foreground text-sm line-clamp-2">
									{{ article.excerpt }}
								</p>
							</div>
							<div
								class="flex items-center justify-between mt-4 pt-4 border-t">
								<div class="flex items-center gap-3">
									<div
										class="w-8 h-8 rounded-full bg-info/10 flex items-center justify-center text-xs font-medium text-info">
										{{ article.author.avatar }}
									</div>
									<div class="text-sm">
										<p class="font-medium">
											{{ article.author.name }}
										</p>
										<p
											class="text-muted-foreground text-xs">
											{{ article.date }} ·
											{{ article.readTime }}
										</p>
									</div>
								</div>
								<UButton
									size="sm"
									color="info"
									variant="link"
									trailing-icon="i-lucide-arrow-right"
									:to="article.link"
									class="group-hover:bg-info-100 dark:group-hover:bg-info-200/20 dark:group-hover:text-white group-focus-visible:font-bold group-focus-visible:bg-info-200/40">
									Read More
								</UButton>
							</div>
						</template>
					</UPageCard>
				</NuxtLink>
			</template>
		</UPageList>
		<UButton
			color="info"
			size="lg"
			variant="outline"
			aria-label="Load More Articles"
			to="#"
			class="mt-10 p-5 w-6/10 self-center justify-center focus-visible:bg-info-200/30 dark:focus-visible:bg-info-200/10 dark:focus-visible:text-gray-100 dark:hover:text-gray-100 transition-all duration-200 ease-in-out">
			Load More Articles
		</UButton>
	</section>
</template>

<script setup lang="ts">
type AllBlogArticlesType = {
	id: number;
	thumbnail: string;
	category: string;
	title: string;
	excerpt: string;
	author: {
		name: string;
		avatar: string;
	};
	date: string;
	readTime: string;
	link: string;
};

const latestArticles: Array<AllBlogArticlesType> = [
	{
		id: 1,
		thumbnail:
			"https://images.unsplash.com/photo-1529074963764-98f45c47344b?w=400",
		category: "Airport Guides",
		title: "Dubai International: Complete Terminal Guide",
		excerpt:
			"Navigate DXB like a pro with our comprehensive guide to terminals, lounges, and hidden gems.",
		author: { name: "Sarah Chen", avatar: "SC" },
		date: "Dec 27, 2024",
		readTime: "10 min",
		link: "#",
	},
	{
		id: 2,
		thumbnail:
			"https://images.unsplash.com/photo-1558368417-57d31049c609?w=400",
		category: "Travel Tips",
		title:
			"How to Get Lounge Access Without a Premium Card",
		excerpt:
			"Five creative ways to enjoy airport lounges even if you don't have elite status.",
		author: { name: "Mike Torres", avatar: "MT" },
		date: "Dec 26, 2024",
		readTime: "6 min",
		link: "#",
	},
	{
		id: 3,
		thumbnail:
			"https://images.unsplash.com/photo-1556388158-158ea5ccacbd?w=400",
		category: "Food & Dining",
		title: "The Rise of Celebrity Chef Airport Restaurants",
		excerpt:
			"From Gordon Ramsay to Wolfgang Puck, airports are becoming foodie destinations.",
		author: { name: "Emma Liu", avatar: "EL" },
		date: "Dec 25, 2024",
		readTime: "7 min",
		link: "#",
	},
	{
		id: 4,
		thumbnail:
			"https://images.unsplash.com/photo-1517400508447-f8dd518b86db?w=400",
		category: "Reviews",
		title:
			"Qatar Airways Al Mourjan: Is It Worth the Hype?",
		excerpt:
			"We spent 8 hours in Doha's flagship lounge to give you the full breakdown.",
		author: { name: "James Park", avatar: "JP" },
		date: "Dec 24, 2024",
		readTime: "9 min",
		link: "#",
	},
];
</script>

<style scoped></style>
