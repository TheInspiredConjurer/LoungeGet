<template>
	<UCard
		class="group overflow-hidden transition-all duration-300 cursor-pointer bg-card"
		:ui="{root: 'ring-0 border-none!'}">
		<div class="relative h-48 overflow-hidden">
			<NuxtImg
				:src="image"
				:alt="title"
				class="size-full object-cover transition-transform duration-500 group-hover:scale-110" />

			<div
				class="absolute inset-0 bg-linear-to-t from-black/60 via-black/20 to-transparent" />

			<div
				class="absolute bottom-3 left-3 flex items-center gap-1 text-white">
				<UIcon
					name="i-heroicons-star-20-solid"
					class="size-4 text-yellow-400" />
				<span class="font-semibold text-sm">{{
					rating
				}}</span>
			</div>
		</div>

		<div class="p-5 space-y-3">
			<div>
				<h3
					class="font-semibold text-lg text-foreground group-hover:text-info transition-colors">
					{{ title }}
				</h3>

				<div
					class="flex items-center gap-1.5 mt-1 text-muted-foreground text-sm">
					<UIcon
						name="i-heroicons-map-pin"
						class="size-4 hidden sm:block" />
					<span>{{ airport }} ({{ airportCode }})</span>
				</div>
			</div>

			<div class="flex flex-wrap gap-2">
				<UBadge
					v-for="(amenityItem, index) in amenities"
					:key=index
					variant="soft"
					color="info"
					class="flex items-center gap-1 text-xs text-black dark:text-gray-100 hover:text-primary-foreground transition-colors">
					<UIcon
						:name="amenityIcon(amenityItem)"
						class="size-3"
						v-if="amenityIcon(amenityItem)" />
					{{ amenityItem }}
				</UBadge>
			</div>

			<div
				class="flex items-center gap-1.5 text-muted-foreground text-sm pt-2 border-t border-border/50">
				<UIcon name="i-heroicons-clock" class="size-4" />
				<span>{{ hours }}</span>
			</div>
		</div>
	</UCard>
</template>

<script setup lang="ts">
const props = defineProps({
	title: String,
	airport: String,
	airportCode: String,
	rating: Number,
	image: String,
	amenities: Array<string>,
	hours: String,
});
type AmenityIconGetter = (name: string) => string | null;

const iconMap: Record<string, string> = {
	wifi: "material-symbols:android-wifi-3-bar",
	dining: "material-symbols:restaurant",
	bar: "material-symbols:restaurant",
	showers: "material-symbols:shower",
	spa: "material-symbols:spa",
	"noodle bar": "material-symbols:ramen-dining",
	"private transfer": "material-symbols:airport-shuttle",
};

const amenityIcon: AmenityIconGetter = (name) =>
	iconMap[name.toLowerCase()] || null;
</script>
