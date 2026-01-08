<template>
	<UCard
		:ui="{
			root: 'divide-none ring-none border-0! bg-gray-100 dark:bg-gray-300 ring-accented p-6	',
			body: 'p-0 sm:p-0 border-b-fuchsia-300',
		}">
		<template #header>
			<div class="flex w-full justify-between items-start">
				<div class="flex flex-col gap-1">
					<h2 class="font-bold dark:text-gray-800">
						{{ review.lounge }}
					</h2>
					<h2 class="text-gray-400 dark:text-gray-600">
						{{ review.airport }} • Visited
						{{ review.visitDate }}
					</h2>
				</div>
				<div class="flex items-center gap-1">
					<UIcon
						v-for="i in 5"
						:key="i"
						name="i-heroicons-star-20-solid"
						class="size-5"
						:class="[
							i <= filledStars
								? 'fill-amber-400 text-amber-400'
								: 'text-info/30',
						]" />
					<h3
						class="font-semibold inline-flex dark:text-gray-800">
						{{ review.rating.toPrecision(2) }}
					</h3>
				</div>
			</div>
		</template>

		<template #default>
			<div class="px-5 pt-3">
				<h3
					class="font-semibold text-lg text-foreground dark:text-black group-hover:text-info transition-colors">
					{{ review.title }}
				</h3>
				<span class="dark:text-gray-900">{{
					review.content
				}}</span>

				<div class="pt-8 space-x-6">
					<UBadge
						v-for="amenity in review.amenities"
						:key="amenity"
						:label="amenity"
						color="info"
						size="lg"
						class="dark:text-gray-900" />
				</div>
			</div>
			<hr class="text-gray-300 mt-8 mx-4" />
		</template>

		<template #footer>
			<div class="flex justify-between items-center gap-2">
				<div class="flex items-center gap-3">
					<UAvatar
						:src="review.reviewer.avatar"
						size="md" />
					<h2
						class="font-medium text-md dark:text-gray-900">
						{{ review.reviewer.name }}
					</h2>
				</div>
				<div class="flex gap-8 justify-center items-center">
					<div class="flex items-center">
						<UAvatar icon="line-md:thumbs-up" size="lg" />
						<h3 class="font-semibold">
							{{ review.helpful }}
						</h3>
					</div>
					<UButton
						to="#"
						target="_blank"
						color="info"
						variant="link"
						>Read More</UButton
					>
				</div>
			</div>
		</template>
	</UCard>
</template>

<script setup lang="ts">
type Review = {
	id: number;
	lounge: string;
	airport: string;
	visitDate: string;
	rating: number;
	title: string;
	content: string;
	amenities: string[];
	helpful: number;
	reviewer: {
		name: string;
		avatar: string;
	};
};
const props = defineProps<{
	review: Review;
}>();

const { review } = props;

const filledStars = computed(() =>
	Math.floor(review.rating)
);
</script>

<style scoped></style>
