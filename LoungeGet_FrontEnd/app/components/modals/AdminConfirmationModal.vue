<template>
	<UModal title="Deletion Action"
		description="This is a modal that is displayed when deleting any model (Airport, Lounge, Amenity, etc. by an admin)"
		:dismissible="false" :close="false" :ui="{
			content: 'bg-red-50',
			header: 'justify-center',
			body: 'text-center',
			footer: 'justify-center',
		}">
		<template #title>
			<h1 class="text-red-600 font-bold">Deleting {{model}}</h1>
		</template>
		<template #description>
			<h1></h1>
		</template>
		<template #body>
			<p class="font-medium dark:text-gray-950">Are you sure you want to delete '{{name}}'?</p>
			<p>THIS ACTION CANNOT BE UNDONE</p>
		</template>
		<template #footer>
			<div class="flex gap-4">
				<UButton color="neutral" label="Cancel" size="xl" type="button" class="cursor-pointer"
					@click="emit('close', false)" />
				<UButton label="Delete" color="error" size="xl" type="button" class="cursor-pointer"
					@click="emit('close', true)" />
			</div>
		</template>
	</UModal>
</template>

<script setup lang="ts">
defineProps<{id: number; model: string, name: string}>();

const emit=defineEmits<{close: [boolean]}>();
</script>
