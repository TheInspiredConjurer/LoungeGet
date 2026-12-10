<template>
	<aside :class="[
		'relative hidden lg:flex flex-col bg-white dark:bg-slate-900 text-slate-200 transition-all duration-300 ease-in-out',
		sidebarCollapsed? 'w-20':'w-64',
	]">
		<!-- Brand -->
		<div class="flex h-16 mb-4 mt-2 items-center gap-2 px-4 transition-all duration-300 ease-in-out"
			:class="sidebarCollapsed? 'ms-2.5':''">
			<NuxtImg src="/onlyplane.png" alt="LoungeGet logo" class="size-8 rounded" placeholder />

			<span
				class="whitespace-nowrap text-lg font-semibold text-slate-800 dark:text-gray-200 transition-all duration-300 ease-in-out pt-1"
				:class="sidebarCollapsed? 'opacity-0':'opacity-100'
					">
				LounGet Admin
			</span>
		</div>

		<!-- Navigation -->
		<nav class="sticky top-16 flex flex-col flex-1 gap-4 overflow-x-hidden px-2">
			<UNavigationMenu :collapsed="sidebarCollapsed" orientation="vertical" highlight popover color="info"
				:items="adminNavigationItems" :ui="{
					list: 'space-y-4',
					link: `text-xl dark:text-gray-200 aria-[current=page]:text-info transition-all duration-300 ease-in-out ${sidebarCollapsed? 'justify-center':'justify-start'}`,
					childList: 'space-y-4 my-4',
					separator: 'bg-info dark:bg-gray-600',
					linkLabel: 'text-wrap',
				}" />
		</nav>
	</aside>
</template>

<script setup lang="ts">
import type {NavigationMenuItem} from "@nuxt/ui";
const route=useRoute();

const {sidebarCollapsed}=defineProps<{
	sidebarCollapsed: boolean;
}>();

const isCurrentPathTheSameAsActiveSidebarMenu=(SidebarMenuParentItemName: "airports"|"terminals"|"lounges"|"amenities"|"reviews"|"blogs"|"users"|"roles"|"reference"|"countries"|"subdivisions"|"cities"|"auditlogs"|"settings"): ComputedRef<boolean> => {
	return computed(() => route.path.includes(SidebarMenuParentItemName));
};

const adminNavigationItems=computed<NavigationMenuItem[][]>(() => [
	[
		{
			label: "Dashboard",
			icon: "i-lucide-layout-dashboard",
			to: "/admin/dashboard/",
		},
		{
			label: "Airports",
			icon: "i-lucide-plane",
			active: isCurrentPathTheSameAsActiveSidebarMenu("airports").value,
			children: [
				{
					label: "All Airports",
					icon: "streamline:earth-airplane-solid",
					to: "/admin/airports/",
				},
				{
					label: "Add Airport",
					icon: "mdi:airplane-plus",
					to: "/admin/airports/add-airport/",
				},
			],
		},
		{
			label: "Terminals",
			icon: "material-symbols:connecting-airports",
			active: isCurrentPathTheSameAsActiveSidebarMenu("terminals").value,
			children: [
				{
					label: "All Terminals",
					icon: "material-symbols:format-list-bulleted",
					to: "/admin/terminals/",
				},
				{
					label: "Add Terminal",
					icon: "material-symbols:add-business",
					to: "/admin/terminals/add-terminal/",
				},
			],
		},
		{
			label: "Lounges",
			icon: "i-lucide-sofa",
			active: isCurrentPathTheSameAsActiveSidebarMenu("lounges").value,
			children: [
				{
					label: "All Lounges",
					icon: "lucide-lab:sunlounger-parasol-sun-palmtree",
					to: "/admin/lounges/",
				},
				{
					label: "Add Lounge",
					icon: "i-lucide-circle-plus",
					to: "/admin/lounges/add-lounge/",
				},
			],
		},
		{
			label: "Amenities",
			icon: "material-symbols:concierge-outline",
			active: isCurrentPathTheSameAsActiveSidebarMenu("amenities").value,
			children: [
				{
					label: "All Amenities",
					icon: "lucide-lab:bell-concierge-dot",
					to: "/admin/amenities/",
				},
				{
					label: "Add Amenity",
					icon: "material-symbols-light:notification-add-rounded",
					to: "/admin/amenities/add/",
				},
			],
		},
		{
			label: "Reviews",
			icon: "i-lucide-star",
			active: isCurrentPathTheSameAsActiveSidebarMenu("reviews").value,
			children: [
				{
					label: "All Reviews",
					icon: "mdi:star-shooting",
					to: "/admin/reviews/",
				},
				{
					label: "Review Moderation Queue",
					icon: "material-symbols:award-star-outline",
					to: "/admin/reviews/moderation-queue/",
				},
			],
		},
		{
			label: "Blogs",
			icon: "i-lucide-pen-line",
			active: isCurrentPathTheSameAsActiveSidebarMenu("blogs").value,
			children: [
				{
					label: "All Blogs",
					icon: "mdi:star-shooting",
					to: "/admin/blogs/",
				},
				{
					label: "Add New Blog",
					icon: "mdi:star-shooting",
					to: "/admin/blogs/add/",
				},
				{
					label: "Blog Moderation Queue",
					icon: "material-symbols:award-star-outline",
					to: "/admin/blogs/moderation-queue/",
				},
			],
		},
		{
			label: "Users",
			icon: "streamline-ultimate:multiple-users-1-bold",
			active: isCurrentPathTheSameAsActiveSidebarMenu("users").value,
			children: [
				{
					label: "All Users",
					icon: "i-lucide-users",
					to: "/admin/users/",
				},
				{
					label: "Invite Users",
					icon: "material-symbols:contact-mail",
					to: "/admin/users/invite",
				},
				{
					label: "User Improvement",
					icon: "material-symbols:person-raised-hand-outline",
					to: "/admin/users/user-improvement",
				},

			],
		},
		{
			label: "Roles",
			icon: "material-symbols:switch-account-outline",
			active: isCurrentPathTheSameAsActiveSidebarMenu("roles").value,
			children: [
				{
					label: "All Roles",
					icon: "uil:user-arrows",
					to: "/admin/roles/",
				},
				{
					label: "Add Role",
					icon: "i-lucide-circle-plus",
					to: "/admin/roles/add/",
				},
				{
					label: "Role Info",
					icon: "material-symbols:ac-unit",
					to: "/admin/roles/role-info/",
				},

			],
		},
		{
			label: "Reference",
			icon: "material-symbols:quick-reference-all",
			active: isCurrentPathTheSameAsActiveSidebarMenu("reference").value,
			children: [
				{
					label: "Countries",
					icon: "material-symbols:counter-1",
					active: isCurrentPathTheSameAsActiveSidebarMenu("countries").value,
					children: [
						{
							label: "All Countries",
							icon: "uil:user-arrows",
							to: "/admin/reference/countries/",
						},
						{
							label: "Add Country",
							icon: "i-lucide-circle-plus",
							to: "/admin/reference/countries/add/",
						}
					]
				},
				{
					label: "Subdivisions",
					icon: "material-symbols:counter-2",
					active: isCurrentPathTheSameAsActiveSidebarMenu("subdivisions").value,
					children: [
						{
							label: "All Subdivisions",
							icon: "uil:user-arrows",
							to: "/admin/reference/subdivisions/",
						},
						{
							label: "Add Subdivisiom",
							icon: "i-lucide-circle-plus",
							to: "/admin/reference/subdivisions/add/",
						}
					]
				},
				{
					label: "Cities",
					icon: "material-symbols:counter-3",
					active: isCurrentPathTheSameAsActiveSidebarMenu("cities").value,
					children: [
						{
							label: "All Cities",
							icon: "uil:user-arrows",
							to: "/admin/reference/cities/",
						},
						{
							label: "Add Subdivisiom",
							icon: "i-lucide-circle-plus",
							to: "/admin/reference/city/add/",
						}
					]
				},

			],
		},
	],
	[
		{
			label: "Audit Logs",
			icon: "material-symbols:switch-account-outline",
			to: "/admin/auditlogs/",
			active: isCurrentPathTheSameAsActiveSidebarMenu("auditlogs").value,
		},
		{
			label: "Settings",
			icon: "i-lucide-settings",
			to: "/admin/settings/",
			active: isCurrentPathTheSameAsActiveSidebarMenu("settings").value,
			children: [
				{label: "All Reviews", to: "/admin/reviews/all"},
				{
					label: "Flagged Reviews",
					to: "/admin/reviews/flagged",
				},
			],
		},
		{
			label: "Sign Out",
			icon: "material-symbols:logout-rounded",
			to: "/admin/logout/",
			
		},
	],
]);
</script>

<style scoped></style>
