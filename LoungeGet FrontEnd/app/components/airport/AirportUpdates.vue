<template>
	<section class="bg-muted/30 py-16">
		<div
			class="container py-16 px-4 sm:px-6 lg:px-14 mx-auto my-12">
			<div class="flex items-center justify-center lg:justify-between mb-8">
				<div class="flex items-start sm:items-center gap-3">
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
					class="hidden lg:block hover:bg-success-100 hover:text-success-400">
					View All News
				</UButton>
			</div>

			<div class="space-y-4">
				<div
					v-for="(post, index) in airportUpdates"
					class="animate-fade-in">
					<UBlogPost
						:title="post.title"
						:description="post.excerpt"
						:image="post.image"
						:date="post.date"
						to="#"
						target="_blank"
						orientation="horizontal"
						variant="outline"
						:ui="{
							root: 'hover:bg-info/10',
							description: 'pr-1',
						}" />
				</div>

				<!-- {activityPosts.map((post, index) => (
              <div 
                key={post.title} 
                class="animate-fade-in"
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <ActivityPost {...post} />
              </div>
            ))} -->
			</div>

			<div class="text-center mt-8 md:hidden">
				<UButton
					variant="subtle"
					color="info"
					href="#"
					class="hover:bg-success-100 hover:text-success-400">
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
	},
];
</script>

<style scoped></style>
