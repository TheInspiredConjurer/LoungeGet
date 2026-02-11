<template>
	
	<NuxtLink
		:to="to"
		class="group relative flex items-center gap-3 rounded-md px-3 py-2 text-sm font-medium transition-colors"
		:class="
			isActive
				? 'bg-slate-800 text-white'
				: 'text-slate-300 hover:bg-slate-800 hover:text-white'
		">
		<div
			class="flex size-6 items-center justify-center transition-all duration-300 ease-in-out"
			:class="
				collapsed ? 'translate-x-3' : 'translate-x-0'
			">
			<Icon :name="icon" class="size-5" />
		</div>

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
	children?: Array<{ label: string; to: string }> | null;
}>();

const route = useRoute();

const button = resolveComponent("UButton");
const link = resolveComponent("NuxtLink");

const isActive = computed(() => {
	if (props.to && route.path === props.to) return true;

	return (
		props.children?.some((child) =>
			route.path.startsWith(child.to),
		) ?? false
	);
});

const hasChildren = computed(
	() => props.children && props.children.length > 0,
);

const open = ref(isActive.value);

watch(isActive, (val) => {
	if (val) open.value = true;
});
</script>
