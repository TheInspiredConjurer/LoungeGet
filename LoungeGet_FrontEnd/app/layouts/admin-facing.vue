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
					:items="breadcrumbs"
					:ui="{
						root: 'p-4 hidden lg:block',
						link: 'text-md',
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
						class="lg:hidden fixed z-20 bottom-0 right-0 xl:hidden" />

					<template #body>
						<UNavigationMenu
							:items="adminNavigation"
							orientation="vertical"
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
import type { NavigationMenuItem } from "@nuxt/ui";
import type { BreadcrumbItem } from "@nuxt/ui";
const sidebarCollapsed = ref(false);
const route=useRoute();

useSeoMeta({
	titleTemplate: (title) =>`${title} - LounGet Admin`
})

const adminNavigation = ref<NavigationMenuItem[][]>([
	[
		{
			label: "Dashboard",
			icon: "i-lucide-layout-dashboard",
			to: "/admin/dashboard/",
		},
		{
			label: "Airports",
			icon: "i-lucide-plane",

			children: [
				{
					label: "All Airports",
					icon: "streamline:earth-airplane-solid",
					to: "/admin/airports/",
				},
				{
					label: "Add Airport",
					icon: "mdi:airplane-plus",
					to: "/admin/airports/add-or-edit/",
				},
			],
		},
		{
			label: "Lounges",
			icon: "i-lucide-sofa",
			children: [
				{
					label: "All Lounges",
					icon: "lucide-lab:sunlounger-parasol-sun-palmtree",
					to: "/admin/lounges/",
				},
				{
					label: "Add Lounge",
					icon: "i-lucide-circle-plus",
					to: "/admin/lounges/add/",
				},
			],
		},
		{
			label: "Amenities",
			icon: "material-symbols:concierge-outline",
			children: [
				{
					label: "All Amenities",
					icon: "lucide-lab:bell-concierge-dot",
					to: "/admin/amenities/",
				},
				{
					label: "Add Amenity",
					icon: "material-symbols-light:notification-add-rounded",
					to: "/admin/amenities/add-or-edit/",
				},
			],
		},
		{
			label: "Reviews",
			icon: "i-lucide-star",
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
					label: "Review Moderation Queue",
					icon: "material-symbols:award-star-outline",
					to: "/admin/reviews/moderation-queue/",
				},
			],
		},
		{
			label: "Users",
			icon: "streamline-ultimate:multiple-users-1-bold",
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
				
			],
		},
		
	],
	[
		{
			label: "Settings",
			icon: "i-lucide-settings",
			to: "/admin/settings/",

			children: [
				{ label: "All Reviews", to: "/admin/reviews/all" },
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

const {breadcrumbs}:any=useBreadcrumbs();

const toggleSidebar = () => {
	sidebarCollapsed.value = !sidebarCollapsed.value;
};
</script>
