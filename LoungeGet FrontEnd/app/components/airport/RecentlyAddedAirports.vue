<template>
	<ClientOnly>
		<div
			class="container py-16 px-4 sm:px-6 lg:px-14 mx-auto my-12">
			<div class="flex flex-col items-start mb-8">
				<div class="flex gap-2 items-center w-full justify-center lg:justify-start">
					<UIcon
						name="material-symbols:av-timer"
						class="size-10 text-info" />
					<div>
						<h2
							class="text-2xl md:text-3xl font-bold text-info dark:text-foreground">
							Recently Added
						</h2>
						<p
							class="text-info dark:text-muted-foreground text-sm mt-1">
							Airports gaining popularity among travelers
						</p>
					</div>
				</div>
				<div class="container mx-auto">
					<UCarousel
						v-slot="{ item }"
						arrows
						:ui="{ item: 'lg:basis-1/3', controls: 'absolute left-1/2 -bottom-8 sm:-bottom-6 lg:static' }"
						:items="recentlyAddedAirports">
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
				</div>
			</div>
		</div>
	</ClientOnly>
</template>

<script setup lang="ts">
type RecentlyAddedAirportsList = {
	name: string;
	city: string;
	country: string;
	code: string;
	loungeCount: number;
	image: string;
	badge?: string;
	link: string,
};
const recentlyAddedAirports: Array<RecentlyAddedAirportsList> = [
	 {
      name: "Berlin Brandenburg Airport",
      city: "Berlin",
      country: "Germany",
      code: "BER",
      loungeCount: 8,
      image: 'https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fsbahn.berlin%2Ffileadmin%2F_processed_%2F5%2F6%2Fcsm_2019-09-22-BER-Luftbild_D856790_5d861dfe95.jpg&f=1&nofb=1&ipt=8e9a52cecfd62be6da455bdba026ab9042af17c2c50fe4ac06f05e6cfb1dbd4a',
      badge: "New",
			link: "#",
    },
    {
      name: "Beijing Daxing International",
      city: "Beijing",
      country: "China",
      code: "PKX",
      loungeCount: 14,
      image: 'https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Flp-cms-production.imgix.net%2Fimage_browser%2Fbeijing%2520daxing.jpg%3Fauto%3Dformat%26q%3D75&f=1&nofb=1&ipt=99fc9270afea414e84e0be57abd762eca4c6b0b824c9c0a26c4a0cd6c755c7ee',
      badge: "New",
			link: "#",
	},
		
];
</script>

<style scoped></style>
