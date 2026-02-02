<template>
	<NuxtLoadingIndicator />

	<div class="flex min-h-screen flex-col">
		<!-- HEADER -->
		<AdminHeader
			:sidebarCollapsed="sidebarCollapsed"
			@toggle-sidebar="toggleSidebar" />

		<!-- BODY -->

		<div class="flex flex-1 overflow-hidden">
			<AdminSidebar :sidebarCollapsed="sidebarCollapsed" />

			<!-- MAIN COLUMN -->
			<div class="flex flex-1 flex-col overflow-hidden">
				<UBreadcrumb
					:items="items"
					:ui="{
						root: 'p-4',
						link: 'text-md aria-[current=page]:text-info dark:aria-[current=page]:text-blue-400',
					}" />
				<main
					class="flex-1 overflow-y-auto bg-slate-200 dark:bg-slate-800 p-6">
					<NuxtPage />
				</main>

				<!-- SlideOver on small screen -->
				<USlideover
					title="Admin Navigation"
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
							:items="adminNavigation"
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

				<!-- FOOTER (content-width only) -->
				<AdminFooter />
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const sidebarCollapsed = ref(false);
import type { BreadcrumbItem } from "@nuxt/ui";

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
			{ label: "All Lounges", to: "/admin/lounges" },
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

const items = ref<BreadcrumbItem[]>([
	{ label: "Admin", icon: "eos-icons:admin", to: "#" },
	{
		label: "DashBoard",
		icon: "material-symbols:dashboard",
		to: "/admin/dashboard/",
		class: "mb-1",
	},
]);

const toggleSidebar = () => {
	sidebarCollapsed.value = !sidebarCollapsed.value;
};
</script>
