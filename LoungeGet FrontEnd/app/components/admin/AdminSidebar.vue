<template>
	<aside
		:class="[
			'relative hidden lg:flex flex-col bg-slate-900 text-slate-200 transition-all duration-300 ease-in-out',
			sidebarCollapsed ? 'w-20' : 'w-64',
		]">
		<!-- Brand -->
		<div
			class="flex h-16 mb-4 mt-2 items-center gap-2 px-4 transition-all duration-300 ease-in-out"
			:class="sidebarCollapsed ? 'ms-3' : ''">
			<NuxtImg
				src="/onlyplane.png"
				alt="LoungeGet logo"
				class="size-8 rounded"
				placeholder />

			<span
				class="whitespace-nowrap text-lg font-semibold transition-opacity duration-200 pt-1"
				:class="
					sidebarCollapsed ? 'opacity-0' : 'opacity-100'
				">
				LounGet Admin
			</span>
		</div>

		<!-- Navigation -->
		<nav
			class="sticky top-16 flex flex-col flex-1 gap-4 overflow-x-hidden px-2">
			<template
				v-for="(link, index) in adminNavigation"
				:key="index">
				<AdminSidebarItem
					:icon="link.icon"
					:label="link.label"
					:to="link.to"
					:collapsed="sidebarCollapsed" />
			</template>

			<NuxtLink
				to="/logout"
				class="mt-auto mb-4 group relative flex items-center gap-3 rounded-md px-3 py-1 text-sm hover:bg-slate-800 font-medium transition-colors">
				<!-- Icon -->
				<div
					class="flex size-6 items-center justify-center transition-all duration-300 ease-in-out"
					:class="
						sidebarCollapsed
							? 'translate-x-3'
							: 'translate-x-0'
					">
					<Icon
						name="material-symbols:logout-rounded"
						class="size-5 group-hover:text-white" />
				</div>

				<!-- Label -->
				<span
					class="whitespace-nowrap transition-all duration-200 group-hover:text-white"
					:class="
						sidebarCollapsed
							? 'opacity-0 translate-x-4'
							: 'opacity-100 translate-x-0'
					">
					Sign Out
				</span>
			</NuxtLink>
		</nav>
	</aside>
</template>

<script setup lang="ts">
const { sidebarCollapsed } = defineProps<{
	sidebarCollapsed: boolean;
}>();

const adminNavigation = [
	{
		label: "Dashboard",
		icon: "i-lucide-layout-dashboard",
		to: "/admin/dashboard",
	},
	{
		label: "Airports",
		icon: "i-lucide-plane",
		to: "/admin/airports",
		children: [
			{ label: "All Airports", to: "/admin/lounges" },
			{ label: "Add Lounge", to: "/admin/lounges/new" },
		],
	},
	{
		label: "Lounges",
		icon: "i-lucide-sofa",
		children: [
			{ label: "All Lounges", to: "/admin/lounges" },
			{ label: "Add Lounge", to: "/admin/lounges/new" },
		],
		to: "/admin/lounges",
	},
	{
		label: "Amenities",
		icon: "i-lucide-concierge-bell",
		children: [
			{ label: "All Amenities", to: "/admin/amenities" },
			{
				label: "Categories",
				to: "/admin/amenities/categories",
			},
		],
		to: "/admin/amenities",
	},
	{
		label: "Reviews",
		icon: "i-lucide-star",
		to: "/admin/reviews",
	},
	{
		label: "Blog",
		icon: "i-lucide-pen-line",
		to: "/admin/blog",
	},
	{
		label: "Users",
		icon: "i-lucide-users",
		to: "/admin/users",
	},
	{
		label: "Analytics",
		icon: "i-lucide-bar-chart",
		to: "/admin/analytics",
	},
	{
		label: "Settings",
		icon: "i-lucide-settings",
		to: "/admin/settings",
	},
];
</script>

<style scoped></style>
