<template>
	<UModal
		:dismissible="false"
		:close="{ onClick: () => emit('close', false) }"
		:ui="{
			content: 'bg-slate-100 dark:bg-slate-200',
			header: 'justify-center',
			body: 'text-center',
			footer: 'justify-center',
		}">
		<template #header>
			<h1 class="text-slate-800 font-bold text-xl">
				Updating...
			</h1>
		</template>
		<template #body>
			<p class="font-medium text-gray-950">
				Please wait while your profile is being updated...
			</p>
			<UProgress color="info" class="min-w-full mt-4" />
		</template>
	</UModal>
</template>

<script setup lang="ts">
const emit = defineEmits<{ close: [boolean] }>();
</script>
