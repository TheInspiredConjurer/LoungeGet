<template>
	<NuxtLink
		:to="to"
		class="group relative flex items-center gap-3 rounded-md px-3 py-2 text-sm font-medium transition-colors"
		:class="
			isActive
				? 'bg-slate-800 text-white'
				: 'text-slate-300 hover:bg-slate-800 hover:text-white'
		">
		<!-- Icon -->
		<div
			class="flex size-6 items-center justify-center transition-all duration-300 ease-in-out"
			:class="
				collapsed ? 'translate-x-3' : 'translate-x-0'
			">
			<Icon :name="icon" class="size-5" />
		</div>

		<!-- Label -->
		<span
			class="whitespace-nowrap transition-all duration-200"
			:class="
				collapsed
					? 'opacity-0 translate-x-4'
					: 'opacity-100 translate-x-0'
			">
			{{ label }}
		</span>
	</NuxtLink>
</template>

<script setup lang="ts">
const props = defineProps<{
	to?: string;
	icon: string;
	label: string;
	collapsed: boolean;
	active?: boolean;
}>();

const route = useRoute();

const isActive = computed(() =>
	route.path.startsWith(props.to ?? ""),
);
</script>
