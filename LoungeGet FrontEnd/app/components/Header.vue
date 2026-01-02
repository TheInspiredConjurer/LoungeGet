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
			<NuxtLink to = "/">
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
				list: 'hidden xl:flex xl:gap-x-2',
				item: 'group hover:bg-none',
				link: 'group-hover:bg-info/10 rounded py-full',
				linkLeadingIcon:
					'group-hover:bg-info group-hover:rounded',
				linkLabel: 'group-hover:text-info',
			}" />

		<template #right>
			<UColorModeButton>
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
					color="neutral"
					variant="subtle"
					to="#" />
				<UButton
					label="Sign up"
					color="info"
					variant="solid"
					to="#" />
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
		to: "#",
		active: route.path.startsWith("/blog"),
	},
]);
</script>

<style scoped></style>
