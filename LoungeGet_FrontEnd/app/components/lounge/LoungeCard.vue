<template>
	<NuxtLink
		:to="link"
		class="p-0 group hover:outline-info focus-visible:outline-1 focus-visible:outline-info transition-all duration-300 ease-in-out ">
		<UCard
			class="transition-all duration-300 ease-in-out cursor-pointer"
			:ui="{
				root: 'ring-0 border-none! bg-gray-200 dark:bg-indigo-800 group-hover:bg-blue-50 dark:group-hover:bg-info/10 group-focus:bg-blue-50 dark:group-focus:bg-info/10! rounded-xl transition-all duration-300 ease-in-out',
			}">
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
						class="text-black dark:text-gray-100 font-semibold text-lg group-hover:text-info group-focus:text-info dark:group-focus:text-info transition-colors duration-200 ease-in-out">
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
						:key="index"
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
					<Icon name="i-heroicons-clock" class="size-4" />
					<span>{{ hours }}</span>
				</div>
			</div>
		</UCard>
	</NuxtLink>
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
	link: String,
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
