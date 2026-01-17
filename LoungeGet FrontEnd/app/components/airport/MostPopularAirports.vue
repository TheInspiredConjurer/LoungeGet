<template>
	<div
		class="container py-16 px-4 sm:px-6 lg:px-14 mx-auto">
		<div class="flex flex-col items-start mb-8">
			<div
				class="flex gap-2 items-center w-full justify-center lg:justify-start">
				<UIcon
					name="mdi:airplane"
					class="size-10 text-info" />
				<div>
					<h2
						class="text-center text-2xl md:text-3xl font-bold text-info dark:text-foreground">
						Most Popular Airports
					</h2>
					<p
						class="text-info dark:text-muted-foreground text-sm mt-1">
						Top destinations for premium lounge experiences
					</p>
				</div>
			</div>
			<div class="container mx-auto">
				<ClientOnly
					fallback="loading most popular airports...">
					<UCarousel
						v-slot="{ item }"
						:ui="{
							item: 'lg:basis-1/3',
							controls:
								'absolute left-1/2 -bottom-8 sm:-bottom-6 lg:static',
						}"
						:items="mostPopularAirports"
						arrows>
						<AirportAirportsCard
							:name="item.name"
							:city="item.city"
							:country="item.country"
							:code="item.code"
							:loungeCount="item.loungeCount"
							:image="item.image"
							:badge="item.badge"
							:link="item.link" />
					</UCarousel>
				</ClientOnly>

				<div class="text-center mt-18 lg:mt-12">
					<UButton
						color="info"
						size="lg"
						variant="outline"
						aria-label="View All Popular Airports"
						to="#"
						class="focus-visible:ring-0 focus-visible:ring-offset-0 focus-visible:bg-info/10 dark:focus-visible:bg-info/30 transition-all duration-200 ease-in-out p-5">
						View All Airports
					</UButton>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type MostPopularAirportsList = {
	name: string;
	city: string;
	country: string;
	code: string;
	loungeCount: number;
	image: string;
	badge?: string;
	link: string;
};
const mostPopularAirports: Array<MostPopularAirportsList> =
	[
		{
			name: "Dubai International Airport",
			city: "Dubai",
			country: "UAE",
			code: "DXB",
			loungeCount: 24,
			image: "https://wallpaperaccess.com/full/2248375.jpg",
			link: "#",
		},
		{
			name: "Singapore Changi Airport",
			city: "Singapore",
			country: "Singapore",
			code: "SIN",
			loungeCount: 18,
			image:
				"https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fwww.theasset.com%2Fstorage%2FImage%2F2021%2FMay%2F1620182136changiairportwebsite.jpg&f=1&nofb=1&ipt=34801cb08807ba4167d1df0044e67465df0c4b4cf040ec86298fa8e53a217218",
			link: "#",
		},
		{
			name: "London Heathrow Airport",
			city: "London",
			country: "United Kingdom",
			code: "LHR",
			loungeCount: 32,
			image:
				"https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fc8.alamy.com%2Fcomp%2FG9DGDB%2Faerial-view-of-the-london-heathrow-airport-G9DGDB.jpg&f=1&nofb=1&ipt=f2e831d3fa1e4bab9f82be248a2003eb69b1b7492ad3599078fce6533bc2b26a",
			link: "#",
		},
		{
			name: "Hong Kong International",
			city: "Hong Kong",
			country: "China",
			code: "HKG",
			loungeCount: 21,
			image:
				"https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fthumbs.dreamstime.com%2Fb%2Fhk-express-airline-fleet-operated-hong-kong-international-airport-hong-kong-hk-express-airline-fleet-operated-358365264.jpg%3Fw%3D768&f=1&nofb=1&ipt=d5684fbd86f0d70225900ac88e9c836a1b8bc21769464241cf00084220c1ba0c",
			link: "#",
		},
	];
</script>

<style scoped></style>
