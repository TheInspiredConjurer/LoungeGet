<template>
	<UCard
		:ui="{
			root: 'bg-card text-card-foreground flex flex-col gap-6 rounded-xl border shadow-sm dark:hover:shadow-info-400 group overflow-hidden border-gray-400/30 hover:shadow-lg transition-all duration-300',
			header:
				'@container grid auto-rows-min items-start gap-2 p-0! size-full',
			body: 'p-0 sm:p-0',
		}">
		<template #header>
			<div class="bg-linear-to-r p-6" :class="color">
				<div class="flex items-center gap-4">
					<div
						class="p-3 bg-white/20 rounded-xl backdrop-blur-sm">
						<UIcon :name="icon" class="size-8 text-white" />
					</div>
					<div>
						<h3 class="text-2xl font-bold text-white select-none">
							{{ title }}
						</h3>
						<p class="text-white/80 text-sm select-none">
							{{ description }}
						</p>
					</div>
				</div>
			</div>
		</template>

		<template #default>
			<div class="p-6 space-y-6">
				<div
					v-for="(amenity, index) in amenities"
					:key="index"
					class="flex items-center gap-3 text-foreground">
					<div class="p-2 bg-muted rounded-lg">
						<UIcon
							:name="amenity.icon"
							class="size-5 text-primary" />
					</div>
					<span class="font-medium">
						{{ amenity.name }}
					</span>
				</div>
			</div>
		</template>
	</UCard>
</template>

<script setup lang="ts">
interface Amenity {
	name: string;
	icon: string;
}

defineProps<{
	title: string;
	description: string;
	icon: string;
	color: string;
	amenities: Amenity[];
}>();
</script>

<style scoped></style>
