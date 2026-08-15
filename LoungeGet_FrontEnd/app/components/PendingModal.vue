<template>
	<UModal
		:dismissible="false"
		:ui="{
			content: 'bg-slate-100 dark:bg-slate-200',
			header: 'justify-center',
			body: 'text-center',
			footer: 'justify-center',
		}">
		<template #header>
			<h1 class="text-slate-800 font-bold text-xl">
				Please Wait
			</h1>
		</template>
		<template #body>
			<p class="font-medium text-gray-950">
        Your request is being processed. Please wait a moment...
			</p>
		</template>
	</UModal>
</template>

<script setup lang="ts">
const emit = defineEmits<{ close: [boolean] }>();
</script>
