<template>
	<UModal :dismissible="false" :close="false" :ui="{
		content: 'bg-slate-100 dark:bg-slate-200',
		header: 'justify-center',
		body: 'text-center',
		title: 'flex items-center gap-1.5 p-4 sm:px-6 min-h-16 justify-center',
		description: 'flex-1 p-4 sm:p-6 overflow-y-auto text-center'
	}">
		<template #title>
			<h1 class="text-slate-800 font-bold text-3xl">
				{{title  ?? 'Please Wait'}}
			</h1>
		</template>
		<template #description>
			<p class="font-medium text-gray-950">
				{{description ?? 'Please wait while your request is being processed...'}}
			</p>
				<UProgress color="info" class="min-w-full mt-4" />
		</template>

	</UModal>
</template>

<script setup lang="ts">
const emit=defineEmits<{close: [boolean]}>();
const {title, description}=defineProps<{
	title?: string;
	description?: string;
}>();
</script>
