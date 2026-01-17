<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<div
			class="flex w-full justify-center lg:justify-between mb-8">
			<div class="flex justify-center items-center gap-2">
				<UIcon
					name="solar:flame-bold"
					class="text-orange-500 size-6" />
				<h2 class="text-2xl font-bold">
					Trending Articles
				</h2>
			</div>
			<UButton
				variant="outline"
				color="neutral"
				href="#"
				trailing-icon="material-symbols:chevron-right"
				size="xl"
				class="hidden lg:flex hover:bg-info-100 hover:text-info dark:hover:bg-gray-300 dark:hover:text-gray-700 focus-visible:bg-info-100 focus-visible:ring-info focus-visible:text-info dark:focus:bg-gray-200 transition-all duration-200 ease-in-out">
				View All Articles
			</UButton>
		</div>
		<div>
			<div
				class="container flex flex-col gap-8 lg:flex-none mx-auto">
				<ClientOnly>
					<UCarousel
						v-slot="{ item }"
						:ui="{
							
							item: 'lg:basis-1/3	',
							controls:
								'absolute left-1/2 -bottom-30 lg:static',
						}"
						arrows
						:items="trendingArticles">
						<NuxtLink :to="item.link" class="group hover:outline-2 hover:outline-info-600 dark:hover:outline-info-600 focus-visible:outline-3 focus-visible:outline-info-600 transition-all duration-200 ease-in-out">
							<UCard
								:ui="{
									root: 'divide-none ring-none border-0! bg-gray-100 dark:bg-gray-300 group-hover:bg-info-50 group-focus:bg-info-50',
									header: 'p-0!',
									body: 'p-0 sm:p-0',
								}">
								<template #header>
									<div
										class="relative h-56 overflow-hidden">
										<NuxtImg
											:src="item.thumbnail"
											:alt="item.title"
											class="size-full object-cover group-hover:scale-105 group-focus:scale-105 transition-transform duration-500" />
										<UBadge
											size="md"
											variant="solid"
											class="select-none rounded-full absolute top-4 left-4 bg-blue-800 dark:bg-blue-600 text-md font-semibold text-white group-hover:bg-blue-800/60 transition-all duration-200 ease-in-out">
											{{ item.category }}
										</UBadge>
									</div>
								</template>

								<template #default>
									<div class="px-5">
										<div class="pt-6 space-y-2">
											<h3
												class="text-center lg:text-left text-xl font-semibold text-black group-hover:text-blue-700 group-focus:text-blue-700 dark:text-gray-900 transition-all duration-200 ease-in-out">
												{{ item.title }}
											</h3>
											<p
												class="text-center lg:text-left dark:text-gray-500 group-hover:text-blue-700 group-focus:text-blue-700  transition-all duration-200 ease-in-out line-clamp-2">
												{{ item.category }}
											</p>
										</div>
									</div>
								</template>

								<template #footer>
									<div
										class="flex justify-center lg:justify-start items-center w-full">
										<div
											class="flex items-center font-light gap-2">
											<UIcon
												name="i-heroicons-clock"
												class="size-4 dark:text-gray-600 dark:group-hover:text-gray-900" />
											<h3
												class="text-sm dark:text-gray-600 dark:group-hover:text-gray-900">
												{{ item.readTime }}
											</h3>
										</div>
									</div>
								</template>
							</UCard>
						</NuxtLink>
					</UCarousel>
				</ClientOnly>
				<UButton
					variant="outline"
					color="neutral"
					href="#"
					trailing-icon="material-symbols:chevron-right"
					size="xl"
					class="self-center lg:hidden hover:bg-info-100 hover:text-info dark:hover:bg-gray-300 dark:hover:text-gray-700 focus-visible:bg-info-100 focus-visible:ring-info focus-visible:text-info dark:focus:bg-gray-200 transition-all duration-200 ease-in-out">
					View All Articles
				</UButton>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type TrendingArticlesType = {
	id: number;
	thumbnail: string;
	category: string;
	title: string;
	readTime: string;
	link: string;
};
const trendingArticles: Array<TrendingArticlesType> = [
	{
		id: 1,
		thumbnail:
			"https://images.unsplash.com/photo-1540339832862-474599807836?w=400",
		category: "Travel Tips",
		title: "10 Hidden Perks of Priority Pass",
		readTime: "5 min",
		link: "#",
	},
	{
		id: 2,
		thumbnail:
			"https://images.unsplash.com/photo-1517400508447-f8dd518b86db?w=400",
		category: "Reviews",
		title: "Singapore Changi: Best Lounges Ranked",
		readTime: "6 min",
		link: "#",
	},
	{
		id: 3,
		thumbnail:
			"https://images.unsplash.com/photo-1556388158-158ea5ccacbd?w=400",
		category: "Food & Dining",
		title: "Michelin-Star Dining at 35,000 Feet",
		readTime: "4 min",
		link: "#",
	},
	{
		id: 4,
		thumbnail:
			"https://images.unsplash.com/photo-1606768666853-403c90a981ad?w=400",
		category: "Business",
		title: "Best Lounges for Remote Work",
		readTime: "7 min",
		link: "#",
	},
	{
		id: 5,
		thumbnail:
			"https://plus.unsplash.com/premium_photo-1664910363712-e9d6efd75622?w=400",
		category: "Guides",
		title: "Sleeping in Airports: A Survival Guide",
		readTime: "5 min",
		link: "#",
	},
];
</script>

<style scoped></style>
