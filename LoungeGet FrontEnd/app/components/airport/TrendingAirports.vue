<template>
		<div
			class="container py-16 px-4 sm:px-6 lg:px-14 mx-auto">
			<div class="flex flex-col items-start mb-8">
				<div class="flex gap-2 items-center w-full justify-center lg:justify-start">
					<UIcon
						name="mdi:trending-up"
						class="size-10 text-info" />
					<div>
						<h2
							class="text-2xl md:text-3xl font-bold text-info dark:text-foreground">
							Trending Airports
						</h2>
						<p
							class="text-info dark:text-muted-foreground text-sm mt-1">
							Airports gaining popularity among travelers
						</p>
					</div>
				</div>
				<div class="container mx-auto">
					<ClientOnly
					fallback="loading trending airports...">
					<UCarousel
					arrows
						v-slot="{ item }"
						:ui="{ item: 'lg:basis-1/3', controls: 'absolute left-1/2 -bottom-8 sm:-bottom-6 lg:static' }"
						:items="trendingAirports">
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
				</div>
			</div>
		</div>
</template>

<script setup lang="ts">
type TrendingAirportsList = {
	name: string;
	city: string;
	country: string;
	code: string;
	loungeCount: number;
	image: string;
	badge?: string;
	link: string;
};
const trendingAirports: Array<TrendingAirportsList> = [
	{
		name: "Istanbul Airport",
		city: "Istanbul",
		country: "Turkey",
		code: "IST",
		loungeCount: 15,
		image:
			"https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fc8.alamy.com%2Fcomp%2FE18AJX%2Fataturk-international-airport-in-istanbul-tukey-E18AJX.jpg&f=1&nofb=1&ipt=9dc0446e1916394854f05eaa4cd85ea3e5bb7425469a8f67d208cd2d54370826",
		badge: "🔥 Hot",
		link: "#",
	},
	{
		name: "Hamad International Airport",
		city: "Doha",
		country: "Qatar",
		code: "DOH",
		loungeCount: 12,
		image:
			"https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fmir-s3-cdn-cf.behance.net%2Fproject_modules%2F2800_opt_1%2Fb8a76518441109.562f0f12817e5.jpg&f=1&nofb=1&ipt=80aa601a246a6213f6f8e1a3894eb05012eb7cb28f86bff2692a0b1dbbf84f4d",
		badge: "⭐ Rising",
		link: "#",
	},
	{
		name: "Incheon International Airport",
		city: "Seoul",
		country: "South Korea",
		code: "ICN",
		loungeCount: 19,
		image:
			"https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fwww.landrumbrown.com%2Fwp-content%2Fuploads%2Fsites%2F32%2F2020%2F10%2F02.jpg&f=1&nofb=1&ipt=65b0a4ecaaedd856b60f15a1ae4e321b809f9deff2b75cb70ce303a663981abf",
		badge: "📈 Trending",
		link: "#",
	},
	{
      name: "Hong Kong International",
      city: "Hong Kong",
      country: "China",
      code: "HKG",
      loungeCount: 21,
      image: 'https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fthumbs.dreamstime.com%2Fb%2Fhk-express-airline-fleet-operated-hong-kong-international-airport-hong-kong-hk-express-airline-fleet-operated-358365264.jpg%3Fw%3D768&f=1&nofb=1&ipt=d5684fbd86f0d70225900ac88e9c836a1b8bc21769464241cf00084220c1ba0c',
			link: "#",
    },
];
</script>

<style scoped></style>
