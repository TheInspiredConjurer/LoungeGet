<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<div class="flex justify-center sm:justify-start items-center gap-3 mb-8">
			<UIcon
				name="i-heroicons-star-20-solid"
				class="size-10 text-yellow-400" />
			<h2 class="font-extrabold text-2xl">
				Editor's Picks
			</h2>
		</div>
		<UPageGrid>
			<UPageCard
				v-for="(pick, index) in editorsPicks" :key="index"
				:ui="{
					container:
						'p-0!',
				}">
				<NuxtLink :to="pick.link" class="group ring-none hover:shadow-xl hover:outline-info dark:hover:outline-info hover:outline-2 hover:shadow-info/30 dark:hover:shadow-gray-500  focus-visible:outline-3 focus-visible:outline-info-600 dark:focus-visible:shadow-xl transition-all duration-200 ease-in-out">
					<div
						class="relative h-56 overflow-hidden rounded-xl">
						<NuxtImg
							:src="pick.image"
							:alt="pick.title"
							class="size-full object-cover group-hover:scale-105 group-focus-visible:scale-105 transition-transform duration-300" />
						<div
							class="absolute inset-0 bg-linear-to-t from-black/70 to-transparent"></div>
						<div
							class="absolute bottom-4 left-4 right-4 text-white text-center sm:text-left">
							<UBadge
								variant="subtle"
								class="bg-info/20 backdrop-blur-sm text-white border-0 mb-2"
								>{{ pick.category }}</UBadge
							>
							<h3 class="text-lg font-semibold group-hover:text-info group-focus-visible:text-info transition-all duration-200 ease-in-out">
								{{ pick.title }}
							</h3>
							<p
								class="text-sm text-white/80 mt-1 flex justify-center sm:justify-start items-center gap-1">
								<UIcon
									name="i-heroicons-clock"
									class="size-3" />
								{{ pick.readTime }}
							</p>
						</div>
					</div>
				</NuxtLink>
			</UPageCard>
		</UPageGrid>
	</div>
</template>

<script setup lang="ts">
type EditorPicksType = {
	id: number;
	image: string;
	category: string;
	title: string;
	readTime: string;
	link: string;
};

const editorsPicks: EditorPicksType[] = [
	{
		id: 1,
		image:
			"https://images.unsplash.com/photo-1540339832862-474599807836?w=600",
		category: "Deep Dive",
		title: "The Future of Airport Lounges: 2025 Trends",
		readTime: "12 min",
		link: "#",
	},
	{
		id: 2,
		image:
			"https://images.unsplash.com/photo-1606768666853-403c90a981ad?w=600",
		category: "Exclusive",
		title:
			"Inside the World's Most Secretive Airline Lounges",
		readTime: "15 min",
		link: "#",
	},
	{
		id: 3,
		image:
			"https://images.unsplash.com/photo-1517400508447-f8dd518b86db?w=600",
		category: "Investigation",
		title: "Why Some Lounges Are Becoming Overcrowded",
		readTime: "10 min",
		link: "#",
	},
];
</script>

<style scoped></style>
