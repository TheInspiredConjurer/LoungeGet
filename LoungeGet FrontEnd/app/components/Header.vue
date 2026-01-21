<template>
	<UHeader
		title="LoungeGet"
		mode="slideover"
		to="/"
		:toggle="toggle"
		:ui="{
			container: 'justify-center xl:justify-between',
			center: 'hidden lg:hidden xl:flex',
			left: 'lg:flex-none xl:flex-1',
			right: 'hidden xl:flex',
		}">
		<template #left>
			<NuxtLink
				to="/"
				class="focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 hover:bg-info/10 transition-all duration-200 ease-in-out">
				<NuxtImg
					src="/logo.svg"
					alt="LoungeGet logo"
					class="h-10"
					fit="cover"
					placeholder />
			</NuxtLink>
		</template>

		<UNavigationMenu
			:items="headerLinks"
			color="info"
			:ui="{
				list: 'hidden xl:flex xl:gap-x-2 ',
				item: 'group hover:bg-none',
				link: 'group-hover:bg-info/10 dark:group-focus:text-white rounded py-full focus-visible:bg-info/10 focus-visible:text-info focus-visible:font-bold dark:focus-visible:bg-info/30 dark:focus-visible:text-white',
				linkLeadingIcon:
					'group-hover:bg-info group-hover:rounded group-focus:text-info dark:group-focus:text-white',
				linkLabel: 'group-hover:text-info ',
			}" />

		<template #right>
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

			<div class="flex gap-2">
				<UButton
					label="Sign in"
					color="info"
					variant="outline"
					class="focus-visible:bg-info/15 dark:focus-visible:bg-info/50 dark:focus-visible:text-white dark:hover:bg-info/50 dark:hover:text-white"
					aria-label="Sign In to LounGet"
					to="/login" />
				<UButton
					label="Sign up"
					color="info"
					variant="solid"
					to="/register"
					aria-label="Sign Up to LounGet" />
			</div>
		</template>
	</UHeader>
</template>

<script setup lang="ts">
import type { NavigationMenuItem } from "@nuxt/ui";

const toggle = ref<boolean>(false);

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
