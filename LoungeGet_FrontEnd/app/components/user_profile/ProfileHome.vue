<template>
	<div class="relative overflow-hidden">
		<div class="absolute inset-0" />
		<div
			class="container bg-gray-100/40 relative mx-auto px-6 md:px-0">
			<div class="min-h-screen">
				<div class="mx-auto max-w-[97%] p-8">
					<div
						class="relative overflow-hidden rounded-4xl bg-white dark:bg-gray-100/78 shadow-xl">
						<div class="relative px-8 pb-8">
							<div
								class="absolute left-1/2 top-20 size-40 -translate-x-1/2 overflow-hidden rounded-full border-4 border-white shadow-xl">
								<NuxtImg
									:src="profilePicture"
									class="size-full object-cover" />
							</div>

							<div class="pt-80 text-center">
								<h1
									class="text-5xl font-bold cursor-default text-foreground dark:text-gray-700">
									{{ getFullName }}
								</h1>

								<h2
									class="mt-3 inline-flex rounded-full px-4 py-1 text-xl font-bold uppercase select-none cursor-default"
									:class="[
										store.profile.role[0]?.name === 'USER'
											? 'bg-blue-700 text-rose-100'
											: 'bg-red-700 text-rose-50',
									]">
									{{ store.profile.role[0]?.name }}
								</h2>

								<div class="mt-6">
									<UButton
										label="Edit Profile"
										color="info"
										variant="outline"
										class="rounded-full text-xl p-4 focus-visible:bg-info/15 dark:focus-visible:bg-info/50 dark:focus-visible:text-white dark:hover:bg-info/50 dark:hover:text-white"
										aria-label="Sign In to LounGet"
										:to="`${store.profile.profile_id}/edit`" />
								</div>
							</div>
						</div>
					</div>
					<div
						class="grid grid-cols-1 gap-6 md:grid-cols-3 mt-8">
						<div
							v-for="stat in stats"
							:key="stat.label"
							class="rounded-3xl bg-white dark:bg-gray-100/78 p-8 text-center shadow-lg dark:text-gray-700">
							<div class="text-5xl font-bold">
								{{ stat.value }}
							</div>

							<div class="mt-2 text-slate-500">
								{{ stat.label }}
							</div>
						</div>
					</div>
					<div
						:class="
							premiumAccess.status
								? 'bg-linear-to-br from-slate-950 via-slate-900 to-slate-800'
								: 'bg-linear-to-br from-red-950 via-red-900 to-red-800'
						"
						class="mt-8 overflow-hidden rounded-4xl p-8 text-white shadow-2xl">
						<div class="flex items-center justify-center">
							<div v-if="premiumAccess.status">
								<h2
									class="text-4xl font-bold text-amber-400">
									Platinum Access
								</h2>

								<div
									class="mt-8 flex flex-col md:flex-row justify-between gap-12">
									<div class="text-center">
										<div class="text-sm text-slate-400">
											Member ID
										</div>

										<div class="text-xl font-semibold">
											PL-28471
										</div>
									</div>

									<div class="text-center">
										<div class="text-sm text-slate-400">
											Valid Until
										</div>

										<div class="text-xl font-semibold">
											Dec 2026
										</div>
									</div>
								</div>
							</div>
							<div v-else>
								<h2
									class="text-4xl font-bold text-amber-400">
									You do not have Premium Access yet!
								</h2>

								<UButton
									label="Buy Premium"
									size="lg"
									to="/premium-access"
									color="info"
									class="mt-8 flex flex-col md:flex-row justify-center text-2xl" />
							</div>
						</div>
					</div>

					<div class="mt-8 grid gap-6 lg:grid-cols-2">
						<div class="rounded-3xl bg-white p-6 shadow-lg">
							<h3
								class="mb-4 text-2xl font-semibold dark:text-gray-700">
								About
							</h3>

							<p class="text-slate-600">
								{{
									store.profile.about ||
									"Wow, so Empty..."
								}}
							</p>
						</div>
						<div class="space-y-6">
							<div
								class="rounded-3xl bg-white p-6 shadow-lg">
								<h3
									class="mb-4 text-2xl font-semibold dark:text-gray-700">
									Active Cards
								</h3>

								<div class="space-y-4">
									<NuxtLink
										v-for="card in cardDetails"
										:key="card.id"
										:to="card.link"
										class="group hover:outline-info hover:bg-info/10 focus-visible:bg-info/40 focus-visible:outline-2 focus-visible:outline-info transition-all duration-100 ease-in-out flex items-center gap-3">
										<div class="font-bold text-blue-700">
											{{ card.name }}
										</div>
										<div>Expires on {{ card.expiry }}</div>
									</NuxtLink>
								</div>
							</div>
						</div>
					</div>

					<div class="mt-6 grid gap-6 lg:grid-cols-2">
						<div class="rounded-3xl bg-white p-6 shadow-lg">
							<h3
								class="mb-6 text-2xl font-semibold dark:text-gray-700">
								Recent Blogs
							</h3>

							<NuxtLink
								v-for="blog in blogs"
								:key="blog.title"
								:to="blog.link"
								class="group rounded-xl focus-visible:outline-2 focus-visible:outline-info focus-visible:outline-offset-2 mb-6 flex gap-4">
								<UIcon
									name="mdi:blogger"
									class="mt-2 size-6 rounded-full bg-blue-500" />
								<div>
									<div
										class="font-medium dark:text-gray-500">
										{{ blog.title }}
									</div>

									<div class="text-sm text-slate-500">
										{{ blog.date }}
									</div>
								</div>
							</NuxtLink>
						</div>
						<div class="space-y-6">
							<div
								class="rounded-3xl bg-white p-6 shadow-lg">
								<h3
									class="mb-6 text-2xl font-semibold dark:text-gray-700">
									Recent Activity
								</h3>

								<NuxtLink
									v-for="activity in recentActivities"
									:key="activity.id"
									:to="activity.link"
									class="rounded-xl group hover:outline-info focus-visible:outline-2 focus-visible:outline-info focus-visible:outline-offset-2 mb-6 flex items-center gap-4">
									<UIcon
										name="material-symbols:barcode-reader-rounded"
										class="mt-2 size-6 rounded-full bg-blue-500" />
									<div
										class="flex flex-col lg:flex-row justify-center lg:justify-start lg:items-center gap-2 group-hover:text-info">
										<div
											class="font-medium text-2xl dark:text-gray-700">
											{{ activity.user }}
										</div>
										<div
											class="font-normal text-xl dark:text-gray-400">
											{{ activity.action }}
										</div>

										<div
											class="text-lg text-slate-500 group-hover:text-info dark:text-slate-500">
											{{ activity.component }}
										</div>
									</div>
								</NuxtLink>
							</div>
						</div>
					</div>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const store = useLoungeGetAppStore();
// type User = {
// 	isAuthenticated: Boolean;
// 	user: {
// 		user_id: string;
// 		email: string;
// 		is_email_verified: boolean;
// 		profile: {
// 			profile_id: string;
// 			profile_picture: string;
// 			name: string;
// 		};
// 	};
// };

const stats: { value: number; label: string }[] = [
	{ value: 5, label: "Blogs" },
	{ value: 8, label: "Reviews" },
	{ value: 16, label: "Edits" },
];

const blogs: {
	id: number;
	title: string;
	date: string;
	link: string;
}[] = [
	{
		id: 1,
		title: "Why airport luxury matters?",
		date: "May 12, 2026",
		link: "#",
	},
	{
		id: 2,
		title: "Safe Flying Etiquetted",
		date: "Apr 28, 2025",
		link: "#",
	},
	{
		id: 3,
		title: "Musings of a frequent traveller",
		date: "Jan 17, 2026",
		link: "#",
	},
];

const recentActivities: {
	id: number;
	user: string;
	action: string;
	component: string;
	link: string;
}[] = [
	{
		id: 1,
		user: "John Doe",
		action: "Created",
		component: "Review",
		link: "#",
	},
	{
		id: 2,
		user: "Sally Shams",
		action: "Updated",
		component: "Lounge",
		link: "#",
	},
	{
		id: 3,
		user: "Mark Robber",
		action: "Deleted",
		component: "Terminal",
		link: "#",
	},
];

const cardDetails: {
	id: number;
	name: string;
	expiry: string;
	link: string;
}[] = [
	{
		id: 1,
		name: "Happy Lounge Card",
		expiry: "20 Jun 2026",
		link: "#",
	},
	{
		id: 2,
		name: "Irrestible Lounge Card",
		expiry: "27 February 2026",
		link: "#",
	},
];

const premiumAccess: {
	id: number;
	status: boolean;
	name: string;
	member_id: string;
	expiry: string;
} = {
	id: 1,
	status: true,
	name: "Platinum Access",
	member_id: "PL-28471",
	expiry: "25 December 2026",
};

const profilePicture: ComputedRef<string>=computed(() => {
	const picture=store.profile.profile_picture;
	if (picture) {
		if (
			picture.startsWith("http://")||
			picture.startsWith("https://")
		) {
			return picture;
		}
		return `${useRuntimeConfig().public.mediaBase}${picture}`;
	}

	return useColorMode().value === "dark"
		? "/default-user-profile-dark.png"
		: "/default-user-profile.png";
});

const getFullName: ComputedRef<string> = computed(() => {
	return `${store.profile.first_name} ${store.profile.middle_name ?? ""} ${store.profile.last_name ?? ""}`;
});
</script>

<style scoped></style>
