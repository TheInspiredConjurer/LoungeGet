<template>
	<NuxtLoadingIndicator />
	<Header></Header>
	<main>
		<UMain>
			<USlideover
				title="Menu"
				:close="{
					color: 'primary',
					variant: 'outline',
					class: 'absolute top-[10vh] rounded-full',
				}">
				<UButton
					color="neutral"
					variant="subtle"
					icon="solar:hamburger-menu-linear"
					class="fixed z-20 bottom-[2dvh] right-[5dvh] xl:hidden data-state-[open]:" />

				<template #body>
					<UNavigationMenu
						:items="headerLinks"
						color="info"
						:ui="{
							root: 'w-full flex-col h-full justify-end',
							list: 'min-w-full flex flex-col items-center justify-center xl:hidden xl:gap-x-2',
							item: 'group hover:bg-none w-full',
							link: 'group-hover:bg-info/10 rounded py-full w-full',
							linkLeadingIcon:
								'group-hover:bg-info group-hover:rounded',
							linkLabel: 'group-hover:text-info',
						}" />
				</template>
			</USlideover>
			<NuxtPage />
		</UMain>
	</main>
	<Footer></Footer>
</template>

<script setup lang="ts">
import type { NavigationMenuItem } from "@nuxt/ui";
const route = useRoute();
const headerLinks = computed<NavigationMenuItem[]>(() => [
	{
		label: "Airports",
		icon: "material-symbols:plane-contrails",
		to: "/airports",
		active: route.path.startsWith("/airports"),
	},
	{
		label: "Browse Lounges",
		icon: "lucide-lab:sunlounger-parasol-sun",
		to: "#",
		active: route.path.startsWith("/lounges"),
	},
	{
		label: "Amenities",
		icon: "ph:bowl-food-bold",
		to: "#",
		active: route.path.startsWith("/amenities"),
	},
	{
		label: "Reviews",
		icon: "material-symbols:rate-review-outline",
		to: "#",
		active: route.path.startsWith("/reviews"),
	},
	{
		label: "Blog",
		icon: "ri:blogger-line",
		to: "#",
		active: route.path.startsWith("/blog"),
	},
]);
</script>

<style scoped></style>
