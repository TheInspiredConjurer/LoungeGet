<template>
	<UModal :dismissible="false" :close="{onClick: () => emit('close', false)}" :ui="{
		content: 'bg-slate-100 dark:bg-slate-200',
		header: 'justify-center',
		body: 'text-center',
		footer: 'justify-center',
	}">
		<template #header>
			<h1 class="text-slate-800 font-bold text-xl">
				{{title}}
			</h1>
		</template>
		<template #body>
			<p class="font-medium text-gray-950">
				{{description}}
			</p>
		</template>
		<template #footer>
			<div class="flex gap-4">
				<UButton color="secondary" label="Cancel" size="xl" type="button" class="cursor-pointer"
					@click="emit('close', false)" />
				<UButton :label=acceptButtonMessage :color=acceptButtonColor size="xl" type="button"
					class="cursor-pointer" @click="emit('close', true)" />
			</div>
		</template>
	</UModal>
</template>

<script setup lang="ts">
defineProps<{title: string; description: string, acceptButtonMessage: string, acceptButtonColor: "neutral"|"error"|"warning"}>()
const emit=defineEmits<{close: [boolean]}>();
</script>
