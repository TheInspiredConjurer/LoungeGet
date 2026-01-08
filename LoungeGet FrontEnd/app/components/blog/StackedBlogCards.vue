<template>
	<section
		id="stacked-blog-cards"
		class="w-full lg:w-13/20 flex flex-col">
		<h1 class="text-2xl font-bold mb-6">Latest Articles</h1>
		<UPageList class="space-y-4">
			<template
				v-for="article in latestArticles"
				:key="article.id">
				<UPageCard
					orientation="horizontal"
					:ui="{
						container:
							'p-0! rounded-xl group cursor-pointer hover:shadow-lg transition-shadow overflow-hidden hover:bg-info/5 duration-500 ease-in-out',
						wrapper:
							'h-full p-4 items-center justify-center',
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
								class="text-lg font-semibold group-hover:text-info transition-colors duration-200 ease-in-out mb-2">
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
									<p class="text-muted-foreground text-xs">
										{{ article.date }} ·
										{{ article.readTime }}
									</p>
								</div>
							</div>
							<UButton
								variant="ghost"
								size="sm"
								color="info"
								trailing-icon="i-lucide-arrow-right"
								to="#"
								class="group-hover:bg-info/20">
								Read More
							</UButton>
						</div>
					</template>
				</UPageCard>
			</template>
		</UPageList>
		<UButton
			color="info"
			size="lg"
			variant="outline"
			aria-label="Load More Articles"
			to="#"
			class="mt-10 p-5 w-6/10 self-center justify-center">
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
	},
];
</script>

<style scoped></style>
