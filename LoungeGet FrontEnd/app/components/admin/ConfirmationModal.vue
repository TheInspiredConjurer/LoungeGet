<script setup lang="ts">
defineProps<{ id: number; model: string }>();

const emit = defineEmits<{ close: [boolean] }>();
</script>

<template>
	<UModal
		:close="{ onClick: () => emit('close', false) }"
		:title="`This modal was opened programmatically ${id} times`"
		:ui="{
			content: 'bg-red-50',
			header: 'justify-center',
			body: 'text-center',
			footer: 'justify-center',
		}">
		<template #header>
			<h1 class="text-red-600 font-bold">
				Deleting {{ model }}
			</h1>
		</template>
		<template #body>
			<p class="font-medium">
				Are you sure you want to delete this
				{{ model.toLowerCase() }}?
			</p>
		</template>
		<template #footer>
			<div class="flex gap-4">
				<UButton
					color="neutral"
					label="Cancel"
					size="xl"
					type="button"
					class="cursor-pointer"
					@click="emit('close', false)" />
				<UButton
					label="Delete"
					color="error"
					size="xl"
					type="button"
					class="cursor-pointer"
					@click="emit('close', true)" />
			</div>
		</template>
	</UModal>
</template>
