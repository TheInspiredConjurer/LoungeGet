<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<div class="space-y-4 mb-12">
			<h2
				class="text-center lg:text-start text-3xl md:text-4xl font-bold text-foreground">
				Featured Lounges
			</h2>
			<p
				class="text-center lg:text-start text-muted-foreground text-lg">
				Explore the world's most exclusive airport lounges
			</p>
		</div>
		<ClientOnly fallback="loading featured lounges...">
			<UCarousel
				v-slot="{ item }"
				:ui="{
					item: 'xl:basis-1/3 overflow-visible my-1',
					controls: 'absolute left-1/2 -bottom-1 lg:static',
				}"
				arrows
				:items="featuredLounges">
				<LoungeCard
					:title="item.title"
					:airport="item.airport"
					:airportCode="item.airportCode"
					:rating="item.rating"
					:image="item.image"
					:amenities="item.amenities"
					:hours="item.hours"
					:link="item.link" />
			</UCarousel>
		</ClientOnly>

		<div class="text-center mt-12">
			<UButton
				color="info"
				size="lg"
				variant="outline"
				aria-label="View All Lounges"
				to="#"
				class="focus-visible:ring-0 focus-visible:ring-offset-0 focus-visible:bg-info/10 dark:focus-visible:bg-info/30 p-5">
				View All Lounges
			</UButton>
		</div>
	</div>
</template>

<script setup lang="ts">
type FeaturedLoungesList = {
	title: string;
	airport: string;
	airportCode: string;
	rating: number;
	image: string;
	amenities: Array<string>;
	hours: string;
	link: string;
};
const featuredLounges: Array<FeaturedLoungesList> = [
	{
		title: "Emirates First Class Lounge",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		rating: 4.8,
		image: "/placeholder_lounges/lounge-1.jpg",
		amenities: ["WiFi", "Dining", "Showers", "Spa"],
		hours: "24 hours open",
		link: "#",
	},
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
	{
		title: "Emirates First Class Lounge",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		rating: 4.8,
		image: "/placeholder_lounges/lounge-1.jpg",
		amenities: ["WiFi", "Dining", "Showers", "Spa"],
		hours: "24 hours open",
		link: "#",
	},
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
	{
		title: "Emirates First Class Lounge",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		rating: 4.8,
		image: "/placeholder_lounges/lounge-1.jpg",
		amenities: ["WiFi", "Dining", "Showers", "Spa"],
		hours: "24/7",
		link: "#",
	},
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
	{
		title: "Emirates First Class Lounge",
		airport: "Dubai International Airport",
		airportCode: "DXB",
		rating: 4.8,
		image: "/placeholder_lounges/lounge-1.jpg",
		amenities: ["WiFi", "Dining", "Showers", "Spa"],
		hours: "24/7",
		link: "#",
	},
	{
		title: "Cathay Pacific The Pier",
		airport: "Hong Kong International",
		airportCode: "HKG",
		rating: 4.7,
		image: "/placeholder_lounges/lounge-2.jpg",
		amenities: ["WiFi", "Dining", "Bar", "Noodle Bar"],
		hours: "5:30 AM - 1:00 AM",
		link: "#",
	},
	{
		title: "Lufthansa First Class Terminal",
		airport: "Frankfurt Airport",
		airportCode: "FRA",
		rating: 4.9,
		image: "/placeholder_lounges/lounge-3.jpg",
		amenities: [
			"WiFi",
			"Dining",
			"Spa",
			"Private Transfer",
		],
		hours: "5:00 AM - 10:00 PM",
		link: "#",
	},
];
</script>

<style scoped></style>
