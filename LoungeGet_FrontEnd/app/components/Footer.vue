<template>
	<footer>
		<UFooterColumns
			:columns="mobileFooterColumns"
			:ui="{
				root: 'flex px-6 items-center justify-between xl:hidden mt-6 xl:mt-0',
				center: 'justify-center ',
				right: 'flex flex-col sm:flex-row mt-0',
				left: 'mb-0',
				link: 'text-info hover:text-success focus-visible:text-success-800 dark:focus-visible:text-success-200 focus-visible:outline-none focus-visible:ring-1 focus-visible:bg-success/10 dark:focus-visible:outline-none dark:focus-visible:ring-1 dark:focus-visible:bg-success/5 transition-all duration-200 ease-in-out',
			}">
			<template #left>
				<div class="flex flex-col">
					<p class="text-muted text-sm">
						&copy; {{ new Date().getFullYear() }}
					</p>
					<p
						class="text-muted text-sm flex items-center gap-1">
						<NuxtLink
							to="https://in.linkedin.com/in/rrm1995"
							class="text-info hover:text-success focus-visible:text-success-800 dark:focus-visible:text-success-200 focus-visible:outline-none focus-visible:ring-1 focus-visible:bg-success/10 dark:focus-visible:outline-none dark:focus-visible:ring-1 dark:focus-visible:bg-success/5 transition-all duration-200 ease-in-out"
							>Ramyak<br class="block sm:hidden" />
							Rohan<br class="block sm:hidden" />
							Mohanty</NuxtLink
						>
					</p>
				</div>
			</template>
			<template #right>
				<UButton
					icon="ic:baseline-facebook"
					color="neutral"
					variant="ghost"
					to="#"
					target="_blank"
					aria-label="Facebook" />
				<UButton
					icon="line-md:twitter-x"
					color="neutral"
					variant="ghost"
					to="#"
					target="_blank"
					aria-label="X" />
				<UButton
					icon="i-simple-icons-github"
					color="neutral"
					variant="ghost"
					to="https://github.com/TheInspiredConjurer"
					target="_blank"
					aria-label="GitHub" />
			</template>
		</UFooterColumns>

		<UFooter
			class="hidden xl:block container mx-auto px-4 sm:px-6 lg:px-14">
			<template #left>
				<div class="flex-col">
					<p class="text-muted text-sm">
						Copyright © 2025 -
						{{ new Date().getFullYear() }}
					</p>
					<p
						class="text-muted text-sm flex items-center gap-1">
						Made with
						<UIcon
							name="material-symbols:favorite"
							class="text-red-600" />
						by
						<NuxtLink
							to="https://in.linkedin.com/in/rrm1995"
							class="text-info hover:text-success focus-visible:text-success-800 dark:focus-visible:text-success-200 focus-visible:outline-none focus-visible:ring-1 focus-visible:bg-success/10 dark:focus-visible:outline-none dark:focus-visible:ring-1 dark:focus-visible:bg-success/5 transition-all duration-200 ease-in-out"
							>Ramyak Rohan Mohanty</NuxtLink
						>
					</p>
				</div>
			</template>

			<UNavigationMenu
				:items="footerLinks"
				variant="link"
				color="info"
				:ui="{
					item: 'group hover:bg-none',
					link: 'group-hover:bg-info/10 rounded py-full focus-visible:bg-info/10 focus-visible:text-info focus-visible:font-bold dark:focus-visible:bg-info/30 dark:focus-visible:text-white',
					linkLeadingIcon:
						'group-hover:bg-info group-hover:rounded group-focus:text-info dark:group-focus:text-white',
					linkLabel: 'group-hover:text-info',
				}" />

			<template #right>
				<UButton
					icon="ic:baseline-facebook"
					color="neutral"
					variant="link"
					to="#"
					target="_blank"
					aria-label="Facebook"
					:ui="{
						base: 'hover:bg-info/20 hover:text-info dark:hover:text-white focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40 focus-visible:text-info dark:focus-visible:text-white',
					}" />
				<UButton
					icon="line-md:twitter-x"
					color="neutral"
					variant="link"
					to="#"
					target="_blank"
					aria-label="X"
					:ui="{
						base: 'hover:bg-info/20 hover:text-info dark:hover:text-white focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40 focus-visible:text-info dark:focus-visible:text-white',
					}" />
				<UButton
					icon="i-simple-icons-github"
					color="neutral"
					variant="link"
					to="https://github.com/TheInspiredConjurer/LounGet"
					target="_blank"
					aria-label="GitHub"
					:ui="{
						base: 'hover:bg-info/20 hover:text-info dark:hover:text-white focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40 focus-visible:text-info dark:focus-visible:text-white',
					}" />
			</template>
		</UFooter>
	</footer>
</template>

<script setup lang="ts">
import type { NavigationMenuItem } from "@nuxt/ui";

const route = useRoute();

const footerLinks = computed<NavigationMenuItem[]>(() => [
	{
		label: "Privacy",
		icon: "ic:baseline-info",
		to: "#",
		active: route.path.startsWith("/privacy"),
	},
	{
		label: "Terms",
		icon: "material-symbols:document-scanner-outline",
		to: "#",
		active: route.path.startsWith("/terms-and-conditions"),
	},
	{
		label: "About Us",
		icon: "material-symbols:user-attributes-outline",
		to: "/about",
		active: route.path.startsWith("/about"),
	},
	{
		label: "Contact Us",
		icon: "material-symbols:add-call",
		to: "#",
	},
]);

import type { FooterColumn } from "@nuxt/ui";

const mobileFooterColumns: FooterColumn[] = [
	{
		label: "Site",
		children: [
			{
				label: "Privacy",
				to: "#",
				active: route.path.startsWith("/about-us"),
			},
			{
				label: "Terms",
				to: "#",
				active: route.path.startsWith(
					"/terms-and-conditions"
				),
			},
			{
				label: "About Us",
				to: "#",
				active: route.path.startsWith("/about"),
			},
			{
				label: "Contact Us",
				to: "#",
			},
		],
	},
];
</script>

<style scoped></style>
