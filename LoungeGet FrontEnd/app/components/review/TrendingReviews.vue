<template>
	<div
		class="container px-4 sm:px-6 lg:px-14 mx-auto py-16 md:pt-24">
		<div
			class="flex items-center justify-center lg:justify-between mb-8">
			<h2
				class="text-2xl md:text-3xl font-bold text-foreground flex items-center gap-2">
				<UIcon
					name="solar:flame-bold"
					class="text-orange-500" />
				Trending Lounge Reviews
			</h2>
		</div>
		<div>
			<UCarousel
				v-slot="{ item }"
				:items="trendingReviews"
				:ui="{
					root: 'max-w-full!',
					item: 'xl:basis-1/3',
					controls:
						'absolute -bottom-15 left-1/2 lg:bottom-[112%] lg:left-[96%]',
				}"
				arrows
				class="w-full max-w-xs mx-auto">
				<UCard
					:ui="{
						root: 'divide-none overflow-auto ring-none border-0! bg-gray-100 dark:bg-gray-300 ring-0',
						body: 'p-0 sm:p-0 border-b-fuchsia-300',
					}">
					<template #header>
						<div
							class="flex w-full justify-between items-start">
							<div class="flex flex-col gap-1">
								<h2 class="font-bold dark:text-gray-800">
									{{ item.lounge }}
								</h2>
								<h2
									class="text-gray-400 dark:text-gray-600">
									{{ item.airportCode }}
								</h2>
							</div>
							<div class="flex items-center gap-1">
								<UIcon
									name="i-heroicons-star-20-solid"
									class="size-4 text-amber-500 dark:text-amber-600" />
								<h3
									class="font-semibold inline-flex text-amber-500 dark:text-amber-600">
									{{ item.rating.toPrecision(2) }}
								</h3>
							</div>
						</div>
					</template>

					<template #default>
						<div class="px-5 pt-3">
							<h3
								class="font-semibold text-lg text-foreground dark:text-black group-hover:text-info transition-colors">
								{{ item.title }}
							</h3>
							<span class="dark:text-gray-900">{{
								item.excerpt
							}}</span>

							<div class="pt-8 space-x-6">
								<UAvatar
									v-for="amenity in item.amenities"
									:key="amenity"
									:icon="amenityIconResolver(amenity)"
									size="lg"
									:ui="{
										root: 'bg-info/10',
										icon: 'text-info',
									}" />
							</div>
						</div>
						<hr class="text-gray-300 mt-8 mx-4" />
					</template>

					<template #footer>
						<div class="flex justify-between">
							<div class="flex items-center gap-2">
								<UAvatar
									:src="item.reviewer.avatar"
									size="md" />
								<h2
									class="font-medium text-md dark:text-gray-900">
									{{ item.reviewer.name }}
								</h2>
							</div>
							<div>
								<UButton
									to="#"
									target="_blank"
									color="info"
									variant="link"
									class="hover:bg-none hover:text-blue-900 focus-visible:text-blue-900 dark:focus:text-gray-900 dark:focus:bg-info-200 transition-all duration-200 ease-in-out"
									title="Read Full Review"
									>Read Full Review</UButton
								>
							</div>
						</div>
					</template>
				</UCard>
			</UCarousel>
		</div>
		<div class="mt-30 lg:mt-15 text-center">
			<UButton
				to="#"
				target="_blank"
				color="info"
				variant="outline"
				size="xl"
				title="View All Trending Reviews"
				class="dark:hover:text-gray-200 dark:focus:text-gray-200 dark:focus:bg-info/40 dark:hover:bg-info/40"
				>View All Trending Reviews</UButton
			>
		</div>
	</div>
</template>

<script setup lang="ts">
type TrendingReviewsType = {
	id: number;
	lounge: string;
	airportCode: string;
	rating: number;
	title: string;
	excerpt: string;
	amenities: Array<string>;
	reviewer: {
		name: string;
		avatar: string;
	};
};
const trendingReviews: Ref<TrendingReviewsType[]> = ref([
	{
		id: 1,
		lounge: "Plaza Premium",
		airportCode: "SIN",
		rating: 4.8,
		title: "Best layover experience ever!",
		excerpt:
			"The food selection was incredible, and the shower facilities were spotless. Perfect for long layovers...",
		amenities: ["wifi", "food", "shower"],
		reviewer: {
			name: "Sarah M.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/125.jpg",
		},
	},
	{
		id: 2,
		lounge: "Cathay Pacific Lounge",
		airportCode: "HKG",
		rating: 4.9,
		title: "Unmatched luxury and service",
		excerpt:
			"From the moment you walk in, you feel like royalty. The noodle bar is a must-try...",
		amenities: ["wifi", "food", "quiet"],
		reviewer: {
			name: "James L.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/80.jpg",
		},
	},
	{
		id: 3,
		lounge: "Emirates First Class",
		airportCode: "DXB",
		rating: 5.0,
		title: "Worth every penny!	",
		excerpt:
			"The spa services and fine dining options make this lounge stand out from all others...",
		amenities: ["wifi", "food", "shower", "quiet"],
		reviewer: {
			name: "Emma K.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/222.jpg",
		},
	},
	{
		id: 4,
		lounge: "Star Alliance",
		airportCode: "LAX",
		rating: 4.6,
		title: "Great for business travelers",
		excerpt:
			"Excellent workspace facilities and fast WiFi. The coffee bar is a nice touch...",
		amenities: ["wifi", "food"],
		reviewer: {
			name: "Michael R.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/104.jpg",
		},
	},
	{
		id: 5,
		lounge: "Qantas First",
		airportCode: "SYD",
		rating: 4.7,
		title: "Australian hospitality at its best",
		excerpt:
			"The spa treatments before a long flight are game-changing. Food quality is top-notch...",
		amenities: ["wifi", "food", "shower"],
		reviewer: {
			name: "Olivia T.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/219.jpg",
		},
	},
	{
		id: 6,
		lounge: "Plaza Premium",
		airportCode: "SIN",
		rating: 4.8,
		title: "Best layover experience ever!",
		excerpt:
			"The food selection was incredible, and the shower facilities were spotless. Perfect for long layovers...",
		amenities: ["wifi", "food", "shower"],
		reviewer: {
			name: "Sarah M.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/169.jpg",
		},
	},
	{
		id: 7,
		lounge: "Cathay Pacific Lounge",
		airportCode: "HKG",
		rating: 4.9,
		title: "Unmatched luxury and service",
		excerpt:
			"From the moment you walk in, you feel like royalty. The noodle bar is a must-try...",
		amenities: ["wifi", "food", "quiet"],
		reviewer: {
			name: "James L.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/115.jpg",
		},
	},
	{
		id: 8,
		lounge: "Emirates First Class",
		airportCode: "DXB",
		rating: 5.0,
		title: "Worth every penny",
		excerpt:
			"The spa services and fine dining options make this lounge stand out from all others...",
		amenities: ["wifi", "food", "shower", "quiet"],
		reviewer: {
			name: "Emma K.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/101.jpg",
		},
	},
	{
		id: 9,
		lounge: "Star Alliance",
		airportCode: "LAX",
		rating: 4.6,
		title: "Great for business travelers",
		excerpt:
			"Excellent workspace facilities and fast WiFi. The coffee bar is a nice touch...",
		amenities: ["wifi", "food"],
		reviewer: {
			name: "Michael R.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/205.jpg",
		},
	},
	{
		id: 10,
		lounge: "Qantas First",
		airportCode: "SYD",
		rating: 4.7,
		title: "Australian hospitality at its best",
		excerpt:
			"The spa treatments before a long flight are game-changing. Food quality is top-notch...",
		amenities: ["wifi", "food", "shower"],
		reviewer: {
			name: "Olivia T.",
			avatar:
				"https://mockmind-api.uifaces.co/content/human/210.jpg",
		},
	},
]);

const amenityIconResolver = (amenity: string): string => {
	switch (amenity.toLowerCase()) {
		case "wifi":
			return "material-symbols:android-wifi-4-bar";
		case "food":
			return "ph:bowl-food-bold";
		case "shower":
			return "mdi:shower";
		case "quiet":
			return "mdi:volume-off";
		default:
			return "mdi:help-circle";
	}
};
</script>

<style scoped></style>
