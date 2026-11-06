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
			<ClientOnly>
				<span
					class="flex gap-x-4"
					v-if="authenticationStatus"
					><UColorModeButton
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
					<UDropdownMenu
						:items="items"
						:content="{ align: 'end', side: 'bottom' }">
						<UButton
							:avatar="{ src: `${avatarUrl}` }"
							:loading="!store.isAuthenticated"
							size="md"
							color="info"
							variant="ghost"
							:ui="{
								base: 'hover:bg-info/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40',
							}" /> </UDropdownMenu
				></span>

				<span class="flex gap-x-4" v-else>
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
				</span>
				<template #fallback>
					<USkeleton class="w-45 h-10" />
				</template>
			</ClientOnly>
		</template>
	</UHeader>
</template>

<script setup lang="ts">
import type {
	NavigationMenuItem,
	DropdownMenuItem,
} from "@nuxt/ui";
import { ModalsAdminConfirmationModal } from "#components";
const store = useLoungeGetAppStore();

const toggle = ref<boolean>(false);

const route = useRoute();
const modal = useOverlay().create(ModalsAdminConfirmationModal);

const items = computed<DropdownMenuItem[][]>(() => [
	[
		{
			label: "My Profile",
			icon: "material-symbols:person-2-outline",
			to: `/profile/${store.user.profile.profile_id}`,
		},
		{
			...(store.user?.role[0]?.name === "ADMIN"
				? {
						label: "Admin",
						icon: "i-lucide-layout-dashboard",
						to: "/admin/dashboard/",
					}
				: {}),
		},
	],
	[
		{
			label: "My Reviews",
			icon: "material-symbols-light:landscape-2-edit-rounded",
			to: `/profile/${store.user.profile.profile_id}/reviews`,
		},
		{
			label: "My Blogs",
			icon: "ri:blogger-fill",
			to: `/profile/${store.user.profile.profile_id}/blogs`,
		},
		{
			label: "My Cards",
			icon: "material-symbols:cards-stack",
			to: `/profile/${store.user.profile.profile_id}/cards`,
		},
	],

	[
		{
			label: "Settings",
			icon: "i-lucide-cog",
			to: `/profile/${store.user.profile.profile_id}/settings`,
		},
		{
			label: "Logout",
			icon: "material-symbols:logout-rounded",
			color: "error",
			onSelect: async (e) => {
				const overlay = useOverlay()
					.create(ModalsAdminConfirmationModal)
					.open();

				const result = await overlay.result;
				if (result) {
					try {
						await $fetch("/accounts/logout/", {
							baseURL: useRuntimeConfig().public.apiBase,
							method: "POST",
							credentials: "include",
						});

						localStorage.clear();
						store.$reset();

						useToast().add({
							title:
								"Successfully Logged Out! Redirecting...",
							icon: "material-symbols:check-circle",
							color: "success",
							duration: 1000,
						});

						setTimeout(() => {
							navigateTo(`/`, { replace: true });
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

const authenticationStatus: ComputedRef<Boolean> = computed(
	() => {
		return store.isAuthenticated;
	},
);

onMounted(() => {});

const headerLinks = computed<NavigationMenuItem[]>(() => [
	{
		label: "Airports",
		icon: "material-symbols:plane-contrails",
		to: "/airports",
		active: route.path.startsWith("/airports"),
	},
	{
		label: "Lounges",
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

const avatarUrl = computed(() => {
	const dbPicture=store.user?.profile?.profile_picture;

	if (dbPicture) {
		// If the DB string already starts with http:// or https://, just return it directly!
		if (
			dbPicture.startsWith("http://") ||
			dbPicture.startsWith("https://")
		) {
			return dbPicture;
		}
		// Otherwise, prepend your media base safely
		return `${useRuntimeConfig().public.mediaBase}${dbPicture}`;
	}

	return useColorMode().value === "dark"
		? "/default-user-profile-dark.png"
		: "/default-user-profile.png";
});
</script>

<style scoped></style>
