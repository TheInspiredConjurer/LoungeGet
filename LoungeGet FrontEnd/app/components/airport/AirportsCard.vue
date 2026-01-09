<template>
	<UCard
		class="group overflow-hidden transition-all duration-300 cursor-pointer bg-card"
		:ui="{ root: 'ring-0 border-none!' }">
		<div class="relative h-48 overflow-hidden">
			<NuxtImg
				:src="image"
				:alt="name"
				class="size-full object-fill transition-transform duration-500 group-hover:scale-110" />
			<div
				class="absolute inset-0 bg-linear-to-t from-black/60 via-black/20 to-transparent" />
			<div class="absolute top-4 left-5 bg-info rounded-xl">
				<h1 class="font-bold text-xl text-white p-2">
					{{ code }}
				</h1>
			</div>

			<div
				v-if="badge"
				class="absolute top-4 right-5 bg-amber-500 rounded-xl">
				<h1 class="font-bold text-xl text-white p-2">
					{{ badge }}
				</h1>
			</div>

			<h3
				class="absolute z-10 p-2 bottom-2 left-3 font-bold text-lg text-white group-hover:text-info transition-colors mb-0">
				{{ name }}
			</h3>
		</div>
		<div
			class="border border-t-0 rounded-b-xl border-gray-500 group-hover:bg-gray-200 dark:group-hover:bg-gray-500 transition-colors p-4 space-y-3">
			<div class="flex items-center gap-1.5 text-sm">
				<UIcon
					name="material-symbols:location-on-outline" />
				<p class="text-muted-foreground">
					{{ city }}, {{ country }}
				</p>
			</div>

			<div
				class="flex items-center justify-between pt-2 border-t border-border/50">
				<div class="flex items-center gap-2">
					<UIcon name="mdi:sofa-outline" />
					<span>{{ loungeCount }} Lounges</span>
				</div>
				<NuxtLink
					:to="link"
					class="text-info hover:text-success focus-visible:text-success-800 dark:focus-visible:text-success-200 focus-visible:outline-none focus-visible:ring-1 focus-visible:bg-success/10 dark:focus-visible:outline-none dark:focus-visible:ring-1 dark:focus-visible:bg-success/5 transition-all duration-200 ease-in-out">
					View Details →
				</NuxtLink>
			</div>
		</div>
	</UCard>
</template>

<script setup lang="ts">
const props = defineProps({
	name: String,
	city: String,
	country: String,
	code: String,
	loungeCount: Number,
	image: String,
	badge: String,
	link: String,
});
</script>
