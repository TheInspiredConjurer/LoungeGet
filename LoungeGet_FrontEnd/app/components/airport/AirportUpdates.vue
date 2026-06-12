<template>
	<section class="bg-muted/30 py-16">
		<div
			class="container py-16 px-4 sm:px-6 lg:px-14 mx-auto my-12">
			<div
				class="flex items-center justify-center lg:justify-between mb-8">
				<div class="flex items-center gap-3">
					<div class="p-2 rounded-lg bg-primary/10">
						<UIcon
							name="lucide:newspaper"
							class="size-5 text-primary" />
					</div>
					<div>
						<h2
							class="text-2xl md:text-3xl font-bold text-info">
							Airport Updates & News
						</h2>
						<p
							class="text-info dark:text-muted-foreground text-sm mt-1">
							Latest activities happening at airports
							worldwide
						</p>
					</div>
				</div>
				<UButton
					variant="subtle"
					color="info"
					href="#"
					size="xl"
					class="hidden lg:block focus-visible:outline-none focus-visible:ring-2 focus-visible:bg-info/20 dark:focus-visible:bg-info/30 dark:focus-visible:text-gray-100 transition-all duration-200 ease-in-out"
					aria-label="View all airport news">
					View All News
				</UButton>
			</div>

			<div class="space-y-10 lg:space-y-4">
				<NuxtLink
					v-for="post in airportUpdates"
					:key="post.link"
					:to="post.link"
					target="_blank"
					class="group block hover:bg-info/10 focus:outline-none focus-visible:ring-2 focus-visible:bg-info/10 focus-visible:ring-info-500 rounded-lg transition-all duration-200 ease-in-out">
					<UBlogPost
						:title="post.title"
						:description="post.excerpt"
						:image="post.image"
						:date="post.date"
						orientation="horizontal"
						variant="soft"
						:ui="{
							title:
								'group-hover:text-info group-focus:text-info transition-color duration-200 ease-in-out',
							description:
								'pr-1 group-hover:text-black group-focus:text-black dark:group-hover:text-white dark:group-focus:text-white transition-all duration-200 ease-in-out',
							image:
								'group-hover:scale-105 group-focus:scale-105 transition-transform duration-200 ease-in-out',
						}" />
				</NuxtLink>
			</div>

			<div class="text-center mt-8 lg:hidden">
				<UButton
					variant="link"
					color="info"
					size="xl"
					href="#"
					class="block lg:hidden hover:bg-info/10 dark:hover:text-gray-100 focus-visible:outline-none focus-visible:ring-2 focus-visible:bg-info/20 dark:focus-visible:bg-info/30 dark:focus-visible:text-gray-100 transition-all duration-200 ease-in-out"
					aria-label="View all airport news">
					View All News
				</UButton>
			</div>
		</div>
	</section>
</template>

<script setup lang="ts">
type AirportUpdatesList = {
	title: string;
	excerpt: string;
	airport: string;
	airportCode: string;
	date: string;
	type: string;
	image: string;
	link: string;
};
const airportUpdates: AirportUpdatesList[] = [
	{
		title:
			"Heathrow Terminal 2 Lounges Undergo Major Renovation",
		excerpt:
			"Several premium lounges at London Heathrow's Terminal 2 are being renovated to offer enhanced amenities including new spa facilities, expanded dining areas, and improved workspace options.",
		airport: "London Heathrow Airport",
		airportCode: "LHR",
		date: "Dec 1, 2024",
		type: "renovation" as const,
		image: "/placeholder_lounges/lounge-3.jpg",
		link: "#",
	},
	{
		title:
			"New Premium Lounge Opening at Singapore Changi Terminal 4",
		excerpt:
			"A state-of-the-art lounge is set to open at Changi Airport's Terminal 4, featuring innovative wellness amenities, local cuisine, and panoramic views of the runway.",
		airport: "Singapore Changi Airport",
		airportCode: "SIN",
		date: "Nov 28, 2024",
		type: "opening" as const,
		image: "/placeholder_lounges/lounge-2.jpg",
		link: "#",
	},
	{
		title:
			"Dubai Airport Temporarily Closes Concourse D for Upgrades",
		excerpt:
			"Dubai International Airport announces temporary closure of Concourse D lounges for a comprehensive upgrade project expected to complete in Q2 2025.",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		date: "Nov 25, 2024",
		type: "closure" as const,
		image: "/placeholder_lounges/lounge-1.jpg",
		link: "#",
	},
	{
		title:
			"JFK Terminal 1 Lounge Network Expansion Announced",
		excerpt:
			"Major US carriers announce plans to expand lounge offerings at JFK Terminal 1, adding over 15,000 square feet of premium passenger space.",
		airport: "John F. Kennedy International",
		airportCode: "JFK",
		date: "Nov 20, 2024",
		type: "update" as const,
		image: "/hero-lounges.jpeg",
		link: "#",
	},
];
</script>

<style scoped></style>
