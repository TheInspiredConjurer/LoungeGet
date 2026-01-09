<template>
	<NuxtLoadingIndicator />
	<Header></Header>
	<main>
		<UMain>
			<USlideover
				title="Menu"
				:close="{
					color: 'info',
					variant: 'subtle',
					class: 'absolute top-[10vh] rounded-full',
				}"
				:ui="{
					footer: 'flex justify-center xl:hidden',
					close: 'text-info',
				}">
				<UButton
					color="info"
					variant="solid"
					icon="solar:hamburger-menu-linear"
					class="fixed z-20 bottom-[1dvh] right-[3dvh] xl:hidden" />

				<template #body>
					<UNavigationMenu
						:items="headerLinks"
						color="info"
						:ui="{
							root: 'w-full flex-col h-full justify-end',
							list: 'flex flex-col items-center justify-center xl:hidden xl:gap-x-2',
							item: 'group hover:bg-none w-full',
							link: 'group-hover:bg-info/10 rounded py-full w-full group/item',
							linkLeadingIcon:
								'group-hover:bg-info group-hover:rounded dark:group-data-[active=]/item:text-white transition-all duration-200 ease-in-out',
							linkLabel:
								'group-hover:text-info dark:group-data-[active=]/item:text-white transition-all duration-200 ease-in-out',
						}" />
				</template>
				<template #footer>
					<div class="flex justify-between w-full gap-2">
						<div>
							<UColorModeButton
								:ui="{
									base: 'cursor-pointer hover:bg-info/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40',
								}">
								<template #fallback>
									<UButton
										loading
										variant="ghost"
										color="neutral" />
								</template>
							</UColorModeButton>
						</div>
						<div class="space-x-2 sm:space-x-4">
							<UButton
								label="Sign in"
								color="info"
								variant="outline"
								class="focus-visible:bg-info/15 dark:focus-visible:bg-info/50 dark:focus-visible:text-white dark:hover:bg-info/50 dark:hover:text-white"
								to="#" />
							<UButton
								label="Sign up"
								color="info"
								variant="solid"
								to="#" />
						</div>
					</div>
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
		to: "/lounges",
		active: route.path.startsWith("/lounges"),
	},
	{
		label: "Amenities",
		icon: "ph:bowl-food-bold",
		to: "/amenities",
		active: route.path.startsWith("/amenities"),
	},
	{
		label: "Reviews",
		icon: "material-symbols:rate-review-outline",
		to: "/reviews",
		active: route.path.startsWith("/reviews"),
	},
	{
		label: "Blog",
		icon: "ri:blogger-line",
		to: "/blogs",
		active: route.path.startsWith("/blog"),
	},
]);
</script>

<style scoped></style>
