<template>
	<ClientOnly>
		<div
			class="pt-6 flex flex-col lg:flex-row flex-wrap items-center justify-center gap-6">
			<span class="text-sm">Popular airports:</span>
			<div
				class="flex flex-wrap items-center justify-center gap-6">
				<template v-for="(value, index) in popularAirports" :key="index">
					<template v-if="index == 4">
						<span>
							<UButton
								color="info"
								variant="solid"
								size="xl"
								class="hidden sm:block cursor-pointer bg-info/30 text-black dark:text-gray-100 hover:bg-info hover:text-white transition-colors"
								:aria-label="`Go to airport ${value.name} (code = ${value.code})`"
								:href="value.href">
								{{ value.code }} - {{ value.name }}
							</UButton>
						</span>
					</template>
					<template v-else>
						<UButton
							color="info"
							variant="solid"
							size="xl"
							class="cursor-pointer bg-info/30 text-black dark:text-gray-100 hover:bg-info hover:text-white transition-colors"
							:aria-label="`Go to airport ${value.name} (code = ${value.code})`"
							:href="value.href">
							{{ value.code }} - {{ value.name }}
						</UButton>
					</template>
				</template>
			</div>
		</div>
	</ClientOnly>
</template>

<script setup lang="ts">
type PopularAirportsList = {
	code: string;
	name: string;
	href: string;
};

const popularAirports: PopularAirportsList[] = [
	{
		code: "JFK",
		name: "New York",
		href: "#",
	},
	{ code: "LHR", name: "London", href: "#" },
	{ code: "DXB", name: "Dubai", href: "#" },
	{
		code: "SIN",
		name: "Singapore",
		href: "#",
	},
	{
		code: "HKG",
		name: "Hong Kong",
		href: "#",
	},
];
</script>

<style scoped></style>
