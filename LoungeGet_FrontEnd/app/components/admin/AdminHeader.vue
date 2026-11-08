<template>
	<header
		class="sticky top-0 z-40 flex h-16 items-center justify-between bg-white dark:bg-slate-900 border-b-indigo-500/30 border-b-2 px-4 shadow">
		<!-- Left -->
		<div class="hidden lg:flex items-center gap-3">
			<UButton variant="solid" :ui="{
				base: 'rounded-md p-2 cursor-pointer bg-info hover:bg-info-700 active:bg-info-600',
			}" @click="$emit('toggle-sidebar')">
				<span class="inline-flex transition-transform duration-300 ease-in-out"
					:class="{'rotate-180': !sidebarCollapsed}">
					<Icon :name="sidebarCollapsed
							? 'solar:hamburger-menu-linear'
							:'material-symbols:close'
						" />
				</span>

			</UButton>

			<span class="font-semibold text-slate-800 dark:text-gray-300">
				Welcome back, {{store.user.profile.first_name}} {{store.user.profile.last_name??null}}
			</span>
		</div>

		<!-- Center -->

		<div class="relative hidden lg:flex items-center ms-50" @focusin="isSearchOpen=true" @focusout="handleFocusOut">
			<!-- Search Button -->
			<button type="button" class="rounded-md p-2 hover:bg-info-100 focus:outline-none focus:ring-2 focus:ring-info-300"
				@click="isSearchOpen=!isSearchOpen" aria-label="Search admin panel">
				<Icon name="streamline:magnifying-glass-circle" class="size-6 mt-1" />
			</button>

			<!-- Search Input -->
			<Transition enter-active-class="transition-all duration-300 ease-in-out" enter-from-class="opacity-0 max-w-0"
				enter-to-class="opacity-100 max-w-72" leave-active-class="transition-all duration-300 ease-in-out"
				leave-from-class="opacity-100 max-w-72" leave-to-class="opacity-0 max-w-0">
				<div v-if="isSearchOpen" class="overflow-hidden">
					<UInput ref="searchInput" v-model="searchQuery" color="info" type="text" placeholder="Search admin..."
						class="ml-2 h-9 w-72 rounded-md border border-slate-300 bg-white px-3 text-sm focus:outline-none focus:ring-2 focus:ring-slate-300"
						@keydown.escape="closeSearch" />
				</div>
			</Transition>
		</div>

		<!-- Right -->
		<div class="hidden lg:flex items-center gap-2">
			<UButton label="Back to Site" href="/" color="info" variant="subtle" class="me-10" />

			<ULocaleSelect name="language" size="xl" v-model="locale" :locales="[en, es, fr]" :ui="{
				base: 'cursor-pointer min-w-fit ps-0 pe-0 bottom-0.5 right-5',
				value: 'hidden',
				leading: 'ps-0',
				trailing: 'pe-0 hidden',
				content: 'min-w-fit mt-6.5',
				viewport: 'min-w-60',
			}">
				<template #value="{locale}">
					<Icon :name="`flag:${locale.flag}`" class="size-4" />
				</template>
			</ULocaleSelect>
			<UButton icon="material-symbols:fullscreen" size="md" color="info" variant="ghost" class=""
				@click="toggleFullScreen" />

			<UColorModeButton :ui="{
				base: 'cursor-pointer hover:bg-info/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 dark:focus-visible:bg-info/40',
			}">
				<template #fallback>
					<UButton loading variant="ghost" color="info" />
				</template>
			</UColorModeButton>

			<UChip color="info">
				<UButton icon="i-lucide-concierge-bell" color="info" variant="ghost" />
			</UChip>
			<ClientOnly fallback="loading...">
				<UDropdownMenu size="xl" :items="items" :content="{align: 'start'}" :ui="{content: 'w-48'}">
					<UButton size="xl" :avatar="{src: `${avatarUrl}`}" :loading="!store.isAuthenticated" color="info"
						variant="ghost" :ui="{base: 'cursor-pointer'}" />
				</UDropdownMenu>
			</ClientOnly>
		</div>

		<span class="mx-auto lg:hidden font-semibold text-slate-800 dark:text-gray-300">
			Welcome back, {{store.user.profile.first_name}}
		</span>
	</header>
</template>

<script setup lang="ts">
import type {DropdownMenuItem} from "@nuxt/ui";
import {ModalsConfirmationModal} from "#components";
import {en, es, fr} from "@nuxt/ui/locale";
defineProps<{sidebarCollapsed: boolean}>();
defineEmits<{(e: "toggle-sidebar"): void}>();
const locale=ref("en");
const store=useLoungeGetAppStore();

const isSearchOpen=ref(false);
const searchQuery=ref("");
const searchInput=ref<HTMLInputElement|null>(null);

watch(isSearchOpen, (open) => {
	if (open) {
		nextTick(() => searchInput.value?.focus);
	}
});

const closeSearch=() => {
	isSearchOpen.value=false;
	searchQuery.value="";
};

const handleFocusOut=(event: FocusEvent) => {
	const currentTarget=event.currentTarget as HTMLElement;
	const relatedTarget=
		event.relatedTarget as HTMLElement|null;

	if (!currentTarget.contains(relatedTarget)) {
		closeSearch();
	}
};

const toggleFullScreen=() => {
	const el=document.documentElement;

	if (!document.fullscreenElement) {
		el.requestFullscreen();
	} else {
		document.exitFullscreen();
	}
};

const items=ref<DropdownMenuItem[]>([
	{label: "Profile", icon: "i-lucide-user", to: `/profile/${store.user.profile.profile_id}/`},
	{
		label: "Account Settings",
		icon: "material-symbols-light:shield-person-rounded",
		to: "#",
	},
	{
		label: "Switch Role",
		icon: "material-symbols-light:compare-arrows",
		to: "#",
	},
	{
		label: "Logout",
		icon: "material-symbols:logout-rounded",
		onSelect: async (e) => {
			const overlay=useOverlay()
				.create(ModalsConfirmationModal)
				.open({title: "Sign Out of Loungeget?", description: 'Are you sure you want to log out of Loungeget?', confirmActionButtonColor: "error", confirmActionMessage: "Log Out"});

			const result=await overlay.result;
			if (result) {
				try {
					await $fetch("/accounts/logout/", {
						baseURL: useRuntimeConfig().public.apiBase,
						method: "POST",
						credentials: "include",
						body: {
							"profile_id": store.user.profile.profile_id
						}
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
						navigateTo(`/`, {replace: true});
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
]);

const avatarUrl=computed(() => {
	const dbPicture=store.user?.profile?.profile_picture;

	if (dbPicture) {
		// If the DB string already starts with http:// or https://, just return it directly!
		if (
			dbPicture.startsWith("http://")||
			dbPicture.startsWith("https://")
		) {
			return dbPicture;
		}
		// Otherwise, prepend your media base safely
		return `${useRuntimeConfig().public.mediaBase}${dbPicture}`;
	}

	return useColorMode().value==="dark"
		? "/default-user-profile-dark.png"
		:"/default-user-profile.png";
});
</script>

<style scoped></style>
