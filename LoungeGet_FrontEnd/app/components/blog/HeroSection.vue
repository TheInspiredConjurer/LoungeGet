<template>
	<div
		class="relative py-16 lg:py-24 bg-linear-to-br from-primary/5 via-background to-accent/5">
		<div class="container mx-auto px-4 sm:px-6 lg:px-14">
			<div class="grid lg:grid-cols-2 gap-12">
				<!-- Left Content -->
				<div class="space-y-6">
					<UBadge
						label="LoungePass Insights"
						size="lg"
						variant="subtle"
						square
						:ui="{
							base: 'flex max-w-fit mx-auto lg:mx-0 bg-info/10 text-info border-0 dark:bg-info/30 select-none',
						}" />
					<h1
						class="text-center lg:text-left text-4xl lg:text-5xl font-bold tracking-tight select-none">
						Travel Better with Insider Airport Knowledge
					</h1>
					<p
						class="text-center lg:text-left text-lg text-muted-foreground max-w-full lg:max-w-lg select-none">
						Tips, deep-dives, lounge secrets & industry
						trends &#8208; all in one place.
					</p>

					<div
						class="flex flex-col lg:flex-row justify-center lg:justify-start gap-3">
						<UButton
							variant="subtle"
							color="info"
							href="#"
							size="xl"
							class="justify-center hover:text-blue-700 hover:bg-info/40 dark:hover:bg-info dark:hover:text-gray-100 focus-visible:bg-info/30 focus-visible:text-blue-700 dark:focus:text-white transition-all duration-200 ease-in-out">
							Browse Articles
						</UButton>
						<UButton
							variant="outline"
							color="neutral"
							href="#"
							icon="material-symbols:mail"
							size="xl"
							class="justify-center hover:bg-info/5 hover:text-gray-600 dark:hover:bg-gray-300 dark:hover:text-gray-700 focus-visible:bg-info/5 focus-visible:text-gray-800 dark:focus:bg-gray-200 transition-all duration-200 ease-in-out">
							Subscribe
						</UButton>
					</div>
				</div>

				<!-- Right - Featured Story Card -->
				<NuxtLink
					:to="featuredStory.link"
					class="hover:outline-2 hover:outline-info focus-visible:outline-2 focus-visible:outline-info group transition-all duration-50 ease-in-out">
					<UCard
					as="div"
						:ui="{
							root: 'divide-none bg-gray-100 dark:bg-gray-300 group-hover:bg-blue-100 group-focus:bg-gray-200 transition-all duration-200 ease-in-out ring-0',
							header: 'p-0!',
							body: 'p-0 sm:p-0',
						}">
						<template #header>
							<div class="relative h-56 overflow-hidden">
								<NuxtImg
									:src="featuredStory.image"
									:alt="featuredStory.title"
									class="size-full object-cover group-hover:scale-105 transition-transform duration-500" />
								<UBadge
									size="md"
									variant="solid"
									class="select-none rounded-full absolute top-4 left-4 bg-info text-md font-semibold text-white group-hover:bg-info/40 transition-all duration-200 ease-in-out">
									{{ featuredStory.category }}
								</UBadge>
							</div>
						</template>

						<template #default>
							<div class="px-5">
								<div class="pt-6 space-y-2">
									<h3
										class="text-center sm:text-left text-xl font-semibold dark:text-gray-900">
										{{ featuredStory.title }}
									</h3>
									<p
										class="text-center sm:text-left dark:text-gray-500 line-clamp-2">
										{{ featuredStory.excerpt }}
									</p>
								</div>
							</div>
						</template>

						<template #footer>
							<div
								class="flex flex-col lg:flex-row gap-4 lg:gap-0 justify-between items-center w-full">
								<div class="flex gap-4">
									<div
										class="flex items-center font-light gap-2">
										<UIcon
											name="i-heroicons-clock"
											class="size-4 dark:text-gray-600" />
										<h3 class="text-sm dark:text-gray-600">
											{{ featuredStory.readTime }}
										</h3>
									</div>
									<div
										class="flex items-center font-light gap-2">
										<UIcon
											name="material-symbols:calendar-month-outline"
											class="size-4 dark:text-gray-600" />
										<h3 class="text-sm dark:text-gray-600">
											{{ featuredStory.date }}
										</h3>
									</div>
								</div>
								<div>
									<UButton
										trailingIcon="material-symbols:chevron-right"
										label="Read More"
										color="info"
										variant="link"
										:to="featuredStory.link"
										target="_blank"
										:aria-label="`Read more about ${featuredStory.title}`"
										class="focus-visible:bg-info focus-visible:text-white group-hover:bg-info/20 dark:group-hover:bg-info dark:group-hover:text-white group-focus-visible:font-bold group-focus-visible:bg-info-200/40" />
								</div>
							</div>
						</template>
					</UCard>
				</NuxtLink>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const featuredStory: {
	image: string;
	category: string;
	title: string;
	excerpt: string;
	readTime: string;
	date: string;
	link: string;
} = {
	image:
		"https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=600",
	category: "Guides",
	title:
		"The Ultimate Guide to Airport Lounge Access in 2024",
	excerpt:
		"Everything you need to know about getting into premium lounges, from credit cards to day passes and membership programs.",
	readTime: "8 min read",
	date: "Dec 28, 2024",
	link: "#",
};
</script>

<style scoped></style>
