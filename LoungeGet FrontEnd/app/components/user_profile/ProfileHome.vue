<template>
	<div class="relative overflow-hidden">
		<div class="absolute inset-0" />
		<div
			class="container bg-gray-100/40 relative mx-auto px-6 md:px-0">
			<div class="min-h-screen">
				<div class="mx-auto max-w-[97%] p-8">
					<div
						class="relative overflow-hidden rounded-4xl bg-white dark:bg-gray-100/78 shadow-xl">
						<div
							class="h-72 bg-cover bg-center"
							style="
								background-image: url(&quot;https://images.unsplash.com/photo-1436491865332-7a61a109cc05&quot;);
							">
							<div class="h-full bg-blue-950/40" />
						</div>

						<div class="relative px-8 pb-8">
							<div
								class="absolute left-1/2 -top-20 h-40 w-40 -translate-x-1/2 overflow-hidden rounded-full border-4 border-white shadow-xl">
								<img
									src="https://images.unsplash.com/photo-1494790108377-be9c29b29330"
									class="h-full w-full object-cover" />
							</div>

							<div class="pt-24 text-center">
								<h1
									class="text-5xl font-bold text-foreground dark:text-gray-700">
									Sarah Johnson
								</h1>

								<h2
									class="mt-3 inline-flex rounded-full bg-blue-800 px-4 py-1 text-sm font-medium text-rose-100">
									User
								</h2>

								<div class="mt-6">
									<UButton
										label="Edit Profile"
										color="info"
										variant="outline"
										class="rounded-full text-xl p-4 focus-visible:bg-info/15 dark:focus-visible:bg-info/50 dark:focus-visible:text-white dark:hover:bg-info/50 dark:hover:text-white"
										aria-label="Sign In to LounGet"
										to="/login" />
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
						class="mt-8 overflow-hidden rounded-4xl bg-linear-to-br from-slate-950 via-slate-900 to-slate-800 p-8 text-white shadow-2xl">
						<div class="flex items-start justify-between">
							<div>
								<h2
									class="text-4xl font-bold text-amber-400">
									Platinum Access
								</h2>

								<div class="mt-8 flex gap-12">
									<div>
										<div class="text-sm text-slate-400">
											Member ID
										</div>

										<div class="text-xl font-semibold">
											PL-28471
										</div>
									</div>

									<div>
										<div class="text-sm text-slate-400">
											Valid Until
										</div>

										<div class="text-xl font-semibold">
											Dec 2026
										</div>
									</div>
								</div>
							</div>

							<div
								class="h-24 w-24 rounded-full border border-amber-500/30 bg-amber-500/10" />
						</div>
					</div>

					<div class="mt-8 grid gap-6 lg:grid-cols-2">
						<div class="rounded-3xl bg-white p-6 shadow-lg">
							<h3 class="mb-4 text-2xl font-semibold">
								About
							</h3>

							<p class="text-slate-600">
								Frequent traveler. Prefers quiet seating and
								vegetarian meals.
							</p>
						</div>
						<div class="rounded-3xl bg-white p-6 shadow-lg">
							<h3 class="mb-4 text-2xl font-semibold">
								Preferences
							</h3>

							<div class="flex flex-wrap gap-3">
								<span
									v-for="item in preferences"
									:key="item"
									class="rounded-full bg-slate-900 px-4 py-2 text-sm text-amber-400">
									{{ item }}
								</span>
							</div>
						</div>
					</div>

					<div class="mt-6 grid gap-6 lg:grid-cols-2">
						<div class="rounded-3xl bg-white p-6 shadow-lg">
							<h3 class="mb-6 text-2xl font-semibold">
								Recent Visits
							</h3>

							<div
								v-for="visit in visits"
								:key="visit.name"
								class="mb-6 flex gap-4">
								<div
									class="mt-2 h-3 w-3 rounded-full bg-amber-500" />

								<div>
									<div class="font-medium">
										{{ visit.name }}
									</div>

									<div class="text-sm text-slate-500">
										{{ visit.date }}
									</div>
								</div>
							</div>
						</div>
						<div class="space-y-6">
							<div
								class="rounded-3xl bg-white p-6 shadow-lg">
								<h3 class="mb-4 text-2xl font-semibold">
									Payment Methods
								</h3>

								<div class="space-y-4">
									<div class="flex items-center gap-3">
										<div class="font-bold text-blue-700">
											VISA
										</div>
										<div>Visa ending in 1234</div>
									</div>

									<div class="flex items-center gap-3">
										<div class="font-bold">MC</div>
										<div>Mastercard ending in 8921</div>
									</div>
								</div>
							</div>
							<div
								class="rounded-3xl bg-white p-6 shadow-lg">
								<h3 class="mb-4 text-2xl font-semibold">
									Settings
								</h3>

								<div class="space-y-4">
									<button class="block w-full text-left">
										Notifications
									</button>

									<button class="block w-full text-left">
										Privacy
									</button>

									<button class="block w-full text-left">
										Membership Benefits
									</button>

									<button class="block w-full text-left">
										Help & Support
									</button>
								</div>
							</div>
						</div>
					</div>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const stats = [
	{ value: 24, label: "Visits" },
	{ value: "12.4K", label: "Points" },
	{ value: 8, label: "Rewards" },
];

const preferences = [
	"Vegetarian Meals",
	"Quiet Zone",
	"Window Seating",
];

const visits = [
	{ name: "Delhi Lounge (T3)", date: "May 12" },
	{ name: "Dubai Lounge", date: "Apr 28" },
	{ name: "Singapore Lounge", date: "Apr 10" },
];
</script>

<style scoped></style>
