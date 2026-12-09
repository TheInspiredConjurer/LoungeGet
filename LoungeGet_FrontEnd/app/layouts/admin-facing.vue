<template>
	<NuxtLoadingIndicator />

	<div class="flex min-h-screen flex-col">
		<!-- HEADER -->
		<AdminHeader :sidebarCollapsed="sidebarCollapsed" @toggle-sidebar="toggleSidebar" />

		<!-- BODY -->

		<div class="flex flex-1 overflow-hidden">
			<AdminSidebar :sidebarCollapsed="sidebarCollapsed" />

			<!-- MAIN COLUMN -->
			<div class="flex flex-1 flex-col overflow-hidden">
				<UBreadcrumb :items="breadcrumbs" :ui="{
					root: 'p-4 hidden lg:block',
					link: 'text-md',
				}" />
				<main class="flex-1 overflow-y-auto bg-slate-200 dark:bg-slate-800 p-6">
					<NuxtPage />
				</main>

				<!-- SlideOver on small screen -->
				<USlideover title="Admin Navigation" :close="{
					color: 'info',
					variant: 'subtle',
					class: 'absolute top-[10vh] rounded-full',
				}" :ui="{
					footer: 'flex justify-center xl:hidden',
					close: 'text-info',
				}">
					<UButton color="info" variant="solid" icon="solar:hamburger-menu-linear"
						class="lg:hidden fixed z-20 bottom-0 right-0 xl:hidden" />

					<template #body>
						<UNavigationMenu :items="smallScreenAdminNavbar" orientation="vertical" color="info" :ui="{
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
								<UColorModeButton :ui="{
									base: 'cursor-pointer hover:bg-info/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40',
								}">
									<template #fallback>
										<UButton loading variant="ghost" color="neutral" />
									</template>
								</UColorModeButton>
							</div>
							<div class="space-x-2 sm:space-x-4">
								<UButton label="Sign in" color="info" variant="outline"
									class="focus-visible:bg-info/15 dark:focus-visible:bg-info/50 dark:focus-visible:text-white dark:hover:bg-info/50 dark:hover:text-white"
									to="#" />
								<UButton label="Sign up" color="info" variant="solid" to="#" />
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
import type {NavigationMenuItem} from "@nuxt/ui";
const sidebarCollapsed=ref(false);
const route=useRoute();
import {ModalsConfirmationModal} from "#components";
const store=useLoungeGetAppStore();

useSeoMeta({
	titleTemplate: (title) => `${title} - LounGet Admin`
})

const isCurrentPathTheSameAsActiveSidebarMenu=(SidebarMenuParentItemName: "airports"|"terminals"|"lounges"|"amenities"|"reviews"|"blogs"|"users"|"roles"|"reference"|"countries"|"subdivisions"|"cities"|"auditlogs"|"settings"): ComputedRef<boolean> => {
	return computed(() => route.path.includes(SidebarMenuParentItemName));
};

const smallScreenAdminNavbar=computed<NavigationMenuItem[][]>(() => [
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
							to: "/admin/reference/subdivision/add/",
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
			onSelect: async (e) => {
				const overlay=useOverlay()
					.create(ModalsConfirmationModal)
					.open({title: "Sign Out of Loungeget?", description: 'Are you sure you want to log out of Loungeget?', confirmActionButtonColor: "error", confirmActionMessage: "Log Out", deletionAction: false});

				const result=await overlay.result;
				if (result) {
					try {
						await useClientSideFetch("/accounts/logout/", {
							method: "POST",
							body: {
								"profile_id": store.profile.profile_id
							}
						});

						useToast().add({
							title:
								"Successfully Logged Out! Redirecting...",
							icon: "material-symbols:check-circle",
							color: "success",
							duration: 1000,
						});

						setTimeout(() => {
							navigateTo(`/`, {replace: true});
							localStorage.clear();
							store.$reset();
						}, 1000);
					} catch (e) {
						console.log(e);
						useToast().add({
							title: `Logout Failed!`,
							color: "error",
							duration: 5000,
						});
					}
				}
			},
		},
	],
]);

const {breadcrumbs}: any=useBreadcrumbs();

const toggleSidebar=() => {
	sidebarCollapsed.value=!sidebarCollapsed.value;
};
</script>
