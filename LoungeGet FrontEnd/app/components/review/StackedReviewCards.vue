<template>
	<section
		id="stacked-review-cards"
		class="w-full lg:w-13/20">
		<h1 class=" text-center lg:text-left text-2xl font-bold mb-6">All Reviews</h1>
		<UPageList class="space-y-4">
			<template
				v-for="(review, index) in allReviews"
				:key="index">
				<ReviewReviewsCard :review="review" />
			</template>
		</UPageList>
		<UPagination
			:page="currentPage"
			:total="totalPages"
			:items-per-page="5"
			:sibling-count="1"
			color="info"
			variant="subtle"
			active-color="info"
			:ui="{
				root: 'mt-6 mx-4',
				list: 'justify-center',
			}" />
	</section>
</template>

<script setup lang="ts">
type AllReviewsType = {
	id: number;
	lounge: string;
	airport: string;
	visitDate: string;
	rating: number;
	title: string;
	content: string;
	amenities: Array<string>;
	helpful: number;
	reviewer: {
		name: string;
		avatar: string;
	};
};

const allReviews: Ref<AllReviewsType[]> = ref([
	{
		id: 1,
		lounge: "Plaza Premium Lounge",
		airport: "Singapore Changi",
		visitDate: "Dec 2024",
		rating: 4.5,
		title: "Excellent facilities but crowded",
		content:
			"The lounge offers great amenities including shower facilities, a wide food selection, and comfortable seating. However, during peak hours it can get quite crowded. The staff were helpful and the WiFi was fast enough for video calls. Would definitely visit again.",
		amenities: [
			"WiFi",
			"Food",
			"Showers",
			"Comfortable Seating",
		],
		helpful: 24,
		reviewer: {
			name: "David Chen",
			avatar: "https://i.pravatar.cc/?img=1",
		},
	},
	{
		id: 2,
		lounge: "British Airways Galleries",
		airport: "London Heathrow",
		visitDate: "Dec 2024",
		rating: 4.0,
		title: "Classic British experience",
		content:
			"A reliable lounge with good food options and a well-stocked bar. The seating areas are spacious and there are plenty of power outlets. The spa services are excellent if you have time. Only downside is it can feel a bit dated compared to newer lounges.",
		amenities: ["WiFi", "Bar", "Spa", "Business Center"],
		helpful: 18,
		reviewer: {
			name: "Amanda Wright",
			avatar: "https://i.pravatar.cc/?img=2",
		},
	},
	{
		id: 3,
		lounge: "Turkish Airlines Lounge",
		airport: "Istanbul Airport",
		visitDate: "Nov 2024",
		rating: 5.0,
		title: "The best lounge I've ever visited",
		content:
			"Absolutely stunning lounge with incredible Turkish hospitality. The food is restaurant-quality with a huge variety. They have a golf simulator, cinema, and even a library. The shower suites are luxurious. This sets the standard for what an airport lounge should be.",
		amenities: [
			"WiFi",
			"Cinema",
			"Golf Simulator",
			"Showers",
			"Library",
		],
		helpful: 42,
		reviewer: {
			name: "Robert Kim",
			avatar: "https://i.pravatar.cc/?img=3",
		},
	},
	{
		id: 4,
		lounge: "Air France Lounge",
		airport: "Paris CDG",
		visitDate: "Nov 2024",
		rating: 3.5,
		title: "Elegant and refined",
		content:
			"Beautiful design with French elegance throughout. The champagne bar is a highlight and the pastries are fresh and delicious. Could use more charging stations but overall a pleasant experience before a long flight.",
		amenities: ["WiFi", "Champagne Bar", "Fine Dining"],
		helpful: 15,
		reviewer: {
			name: "Sophie Martin",
			avatar: "https://i.pravatar.cc/?img=4",
		},
	},
]);

const totalPages: Ref<number> = ref(100);
const currentPage: Ref<number> = ref(1);
</script>

<style scoped></style>
