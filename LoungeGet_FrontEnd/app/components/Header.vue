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

		<template v-if="store.isAuthenticated" #right>
			<LazyUDropdownMenu :items="items">
				<LazyUAvatar
					:src="
						store.user.profile.profile_picture ||
						'default-user-profile.png'
					" />
			</LazyUDropdownMenu>
			<!-- <UColorModeButtonUncaught (in promise) TypeError: can't access property "nodeName", currentRef.value.$el is null
				:ui="{
					base: 'cursor-pointer hover:bg-info/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40',
				}">
				<template #fallback>
					<UButton
						loading
						variant="ghost"
						color="neutral" />
				</template>
			</UColorModeButton> -->

			<!-- <div class="flex gap-2">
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
			</div> -->
		</template>

		<template v-else #right>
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
import { useLoungeGetAppStore } from "~/store/LoungetStore";
const store = useLoungeGetAppStore();

const toggle = ref<boolean>(false);

const route = useRoute();

import type { DropdownMenuItem } from "@nuxt/ui";

const items = ref<DropdownMenuItem[][]>([
	[
		{
			label: `${store.user.profile.name}`,
			avatar: {
				src: store.user.profile.profile_picture || 'default-user-profile.png',
				loading: "lazy",
			},
			type: "label",
		},
	],
	[
		{ label: "Profile", icon: "i-lucide-user" },
		{ label: "Billing", icon: "i-lucide-credit-card" },
		{
			label: "Settings",
			icon: "i-lucide-cog",
			kbds: [","],
		},
		{
			label: "Keyboard shortcuts",
			icon: "i-lucide-monitor",
		},
	],
	[
		{
			label: "Team",
			icon: "i-lucide-users",
			filter: { placeholder: "Search members..." },
			children: [
				[
					{
						label: "benjamincanac",
						avatar: {
							src: "https://github.com/benjamincanac.png",
							loading: "lazy",
						},
					},
					{
						label: "HugoRCD",
						avatar: {
							src: "https://github.com/HugoRCD.png",
							loading: "lazy",
						},
					},
					{
						label: "romhml",
						avatar: {
							src: "https://github.com/romhml.png",
							loading: "lazy",
						},
					},
					{
						label: "sandros94",
						avatar: {
							src: "https://github.com/sandros94.png",
							loading: "lazy",
						},
					},
					{
						label: "hywax",
						avatar: {
							src: "https://github.com/hywax.png",
							loading: "lazy",
						},
					},
					{
						label: "J-Michalek",
						avatar: {
							src: "https://github.com/J-Michalek.png",
							loading: "lazy",
						},
					},
					{
						label: "genu",
						avatar: {
							src: "https://github.com/genu.png",
							loading: "lazy",
						},
					},
				],
			],
		},
		{
			label: "Invite users",
			icon: "i-lucide-user-plus",
			children: [
				[
					{ label: "Email", icon: "i-lucide-mail" },
					{
						label: "Message",
						icon: "i-lucide-message-square",
					},
				],
				[
					{
						label: "More",
						icon: "i-lucide-circle-plus",
						children: [
							{
								label: "Import from Slack",
								icon: "i-simple-icons-slack",
								to: "https://slack.com",
								target: "_blank",
							},
							{
								label: "Import from Trello",
								icon: "i-simple-icons-trello",
							},
							{
								label: "Import from Asana",
								icon: "i-simple-icons-asana",
							},
						],
					},
				],
			],
		},
		{
			label: "New team",
			icon: "i-lucide-plus",
			kbds: ["meta", "n"],
		},
	],
	[
		{
			label: "GitHub",
			icon: "i-simple-icons-github",
			to: "https://github.com/nuxt/ui",
			target: "_blank",
		},
		{
			label: "Support",
			icon: "i-lucide-life-buoy",
			to: "/docs/components/dropdown-menu",
		},
		{
			label: "API",
			icon: "i-lucide-cloud",
			disabled: true,
		},
	],
	[
		{
			label: "Logout",
			icon: "i-lucide-log-out",
			color: "error",
			kbds: ["shift", "meta", "q"],
		},
	],
]);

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
