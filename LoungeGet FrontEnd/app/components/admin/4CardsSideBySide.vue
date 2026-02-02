<template>
	<div
		class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-2 xl:grid-cols-4 gap-4">
		<NuxtLink
			to="#"
			class="group block rounded-xl focus-visible:outline-2 focus-visible:outline-info focus-visible:outline-offset-2">
			<UCard
				:ui="{
					root: `
        border-0 ring-0 outline-none
        bg-white dark:bg-slate-900
        transition-all duration-200 ease-in-out
        group-hover:bg-info/5
        dark:group-hover:bg-info/10
        group-focus-visible:bg-info/5
        dark:group-focus-visible:bg-info/10
      `,
					footer: 'text-center',
				}">
				<!-- Body -->
				<div class="flex items-start justify-between mb-4">
					<div class="flex items-center gap-5">
						<!-- Icon -->
						<UAvatar
							size="xl"
							class="bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-200 group-hover:bg-info-200 dark:group-hover:bg-info/30 transition-all duration-200 ease-in-out">
							<Icon
								name="lucide-lab:sunlounger-parasol-sun"
								class="text-2xl" />
						</UAvatar>

						<!-- Text -->
						<div>
							<div>
								<p
									class="text-3xl font-bold leading-tight text-slate-900 dark:text-white group-hover:text-info group-focus-visible:text-info transition-all duration-200 ease-in-out">
									1248
								</p>

								<p
									class="mt-1 text-base font-semibold text-slate-700 dark:text-slate-300 group-hover:text-info/70 group-focus-visible:text-info/70 transition-all duration-150 ease-in-out">
									Total Lounges
								</p>
							</div>
						</div>
					</div>
				</div>
				<span
					class="mt-6 ms-15 text-sm font-medium text-info-600 group-hover:text-info-800 dark:text-white dark:group-hover:text-gray-400 transition-colors duration-150 ease-in-out text-wrap">
					+12 this month
				</span>
				<!-- Footer -->
				<template #footer>
					<span
						class="text-info text-sm font-medium group-hover:font-semibold group-focus-visible:font-semibold transition-all duration-150 ease-in-out">
						Lounges List
						<UIcon
							name="i-lucide-arrow-right"
							class="align-middle" />
					</span>
				</template>
			</UCard>
		</NuxtLink>

		<NuxtLink
			to="#"
			class="group block rounded-xl focus-visible:outline-2 focus-visible:outline-info focus-visible:outline-offset-2">
			<UCard
				:ui="{
					root: `
        border-0 ring-0 outline-none
        bg-white dark:bg-slate-900
        transition-all duration-200 ease-in-out
        group-hover:bg-info/5
        dark:group-hover:bg-info/10
        group-focus-visible:bg-info/5
        dark:group-focus-visible:bg-info/10
      `,
					footer: 'text-center',
				}">
				<!-- Body -->
				<div class="flex items-start justify-between mb-4">
					<div class="flex items-center gap-5">
						<!-- Icon -->
						<UAvatar
							size="xl"
							class="bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-200 group-hover:bg-info-200 dark:group-hover:bg-info/30 transition-all duration-200 ease-in-out">
							<Icon name="mdi:airplane" class="text-2xl" />
						</UAvatar>

						<!-- Text -->
						<div>
							<div>
								<p
									class="text-3xl font-bold leading-tight text-slate-900 dark:text-white group-hover:text-info group-focus-visible:text-info transition-all duration-200 ease-in-out">
									182
								</p>

								<p
									class="mt-1 text-base font-semibold text-slate-700 dark:text-slate-300 group-hover:text-info/70 group-focus-visible:text-info/70 transition-all duration-150 ease-in-out">
									Active Airports
								</p>
							</div>
						</div>
					</div>
				</div>
				<span
					class="mt-6 ms-15 text-sm font-medium text-info-600 group-hover:text-info-800 dark:text-white dark:group-hover:text-gray-400 transition-colors duration-150 ease-in-out text-wrap">
					+3 added
				</span>
				<!-- Footer -->
				<template #footer>
					<span
						class="text-info text-sm font-medium group-hover:font-semibold group-focus-visible:font-semibold transition-all duration-150 ease-in-out">
						Airports List
						<UIcon
							name="i-lucide-arrow-right"
							class="align-middle" />
					</span>
				</template>
			</UCard>
		</NuxtLink>

		<NuxtLink
			to="#"
			class="group block rounded-xl focus-visible:outline-2 focus-visible:outline-info focus-visible:outline-offset-2">
			<UCard
				:ui="{
					root: `
        border-0 ring-0 outline-none
        bg-white dark:bg-slate-900
        transition-all duration-200 ease-in-out
        group-hover:bg-info/5
        dark:group-hover:bg-info/10
        group-focus-visible:bg-info/5
        dark:group-focus-visible:bg-info/10
      `,
					footer: 'text-center',
				}">
				<!-- Body -->
				<div class="flex items-start justify-between mb-4">
					<div class="flex items-center gap-5">
						<!-- Icon -->
						<UAvatar
							size="xl"
							class="bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-200 group-hover:bg-info-200 dark:group-hover:bg-info/30 transition-all duration-200 ease-in-out">
							<Icon
								name="i-lucide-star"
								class="text-2xl" />
						</UAvatar>

						<!-- Text -->
						<div>
							<div>
								<p
									class="text-3xl font-bold leading-tight text-slate-900 dark:text-white group-hover:text-info group-focus-visible:text-info transition-all duration-200 ease-in-out">
									12430
								</p>

								<p
									class="mt-1 text-base font-semibold text-slate-700 dark:text-slate-300 group-hover:text-info/70 group-focus-visible:text-info/70 transition-all duration-150 ease-in-out">
									Reviews
								</p>
							</div>
						</div>
					</div>
				</div>
				<span
					class="mt-6 ms-15 text-sm font-medium text-info-600 group-hover:text-info-800 dark:text-white dark:group-hover:text-gray-400 transition-colors duration-150 ease-in-out text-wrap">
					+8% MoM
				</span>
				<!-- Footer -->
				<template #footer>
					<span
						class="text-info text-sm font-medium group-hover:font-semibold group-focus-visible:font-semibold transition-all duration-150 ease-in-out">
						Reviews List
						<UIcon
							name="i-lucide-arrow-right"
							class="align-middle" />
					</span>
				</template>
			</UCard>
			</NuxtLink>
		
		
		
		<NuxtLink
			to="#"
			class="group block rounded-xl focus-visible:outline-2 focus-visible:outline-info focus-visible:outline-offset-2">
			<UCard
				:ui="{
					root: `
        border-0 ring-0 outline-none
        bg-white dark:bg-slate-900
        transition-all duration-200 ease-in-out
        group-hover:bg-info/5
        dark:group-hover:bg-info/10
        group-focus-visible:bg-info/5
        dark:group-focus-visible:bg-info/10
      `,
					footer: 'text-center',
				}">
				<!-- Body -->
				<div class="flex items-start justify-between mb-4">
					<div class="flex items-center gap-5">
						<!-- Icon -->
						<UAvatar
							size="xl"
							class="bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-200 group-hover:bg-info-200 dark:group-hover:bg-info/30 transition-all duration-200 ease-in-out">
							<Icon
								name="i-lucide-users"
								class="text-2xl" />
						</UAvatar>

						<!-- Text -->
						<div>
							<div>
								<p
									class="text-3xl font-bold leading-tight text-slate-900 dark:text-white group-hover:text-info group-focus-visible:text-info transition-all duration-200 ease-in-out">
									28300
								</p>

								<p
									class="mt-1 text-base font-semibold text-slate-700 dark:text-slate-300 group-hover:text-info/70 group-focus-visible:text-info/70 transition-all duration-150 ease-in-out">
									Monthly Active Users
								</p>
							</div>
						</div>
					</div>
				</div>
				<span
					class="mt-6 ms-15 text-sm font-medium text-success-600 group-hover:text-success-800 dark:text-white dark:group-hover:text-gray-400 transition-colors duration-150 ease-in-out text-wrap">
					+6.2%
				</span>
				<!-- Footer -->
				<template #footer>
					<span
						class="text-info text-sm font-medium group-hover:font-semibold group-focus-visible:font-semibold transition-all duration-150 ease-in-out">
						Users List
						<UIcon
							name="i-lucide-arrow-right"
							class="align-middle" />
					</span>
				</template>
			</UCard>
		</NuxtLink>
	</div>
</template>

<script setup lang="ts">
import type { DropdownMenuItem } from "@nuxt/ui";

const items = ref<DropdownMenuItem[][]>([
	[
		{
			label: "Benjamin",
			avatar: {
				src: "https://github.com/benjamincanac.png",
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
		{ label: "Team", icon: "i-lucide-users" },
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
				[{ label: "More", icon: "i-lucide-circle-plus" }],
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
			kbds: ["shift", "meta", "q"],
		},
	],
]);

const value = ref(56);
</script>

<style scoped></style>
