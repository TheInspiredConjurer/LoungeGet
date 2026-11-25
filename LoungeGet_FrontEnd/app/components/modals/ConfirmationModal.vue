<template>
	<UModal v-if="admin" :title="title" :description="description" :dismissible="false" :ui="{
		content: `bg-${deletionAction ? 'red-50': 'neutral-500'}`,
		description: 'space-y-5 mt-6',
		header: 'justify-center',
		body: 'text-center',
		footer: 'justify-center',

	}">
		<template #title>
			<h1 v-if="modelType" class="text-red-600 text-center text-2xl font-bold">Deleting {{modelType}}</h1>
			<h3 v-else class="text-red-600 text-center text-2xl font-bold">{{title}}</h3>
		</template>

		<template #description>
			<p v-if="name" class="font-medium dark:text-gray-950">Are you sure you want to delete '{{name}}'?</p>
			<p v-if="name" class="uppercase font-bold text-center text-lg">THIS ACTION CANNOT BE UNDONE</p>
			<p v-else class="font-medium text-center text-lg">{{description}}</p>
		</template>

		<!-- <template #body>
			
		</template> -->
		<template #footer>
			<div class="flex gap-4">
				<UButton color="neutral" label="Cancel" size="xl" type="button" class="cursor-pointer"
					@click="emit('close', false)" />
				<UButton :label="confirmActionMessage" :color="confirmActionButtonColor" size="xl" type="button" class="cursor-pointer"
					@click="emit('close', true)" />
			</div>
		</template>
	</UModal>
	<UModal v-else :dismissible="false" :title="title" :description="description" :close="false" :ui="{
		content: 'bg-slate-100 dark:bg-slate-200',
		header: 'justify-center',
		body: 'text-center',
		footer: 'justify-center',
	}">
		<template #title>
			<h1 class="text-slate-800 font-bold text-center text-xl my-2">
				{{title.trim()}}
			</h1>
		</template>
		<template #description>
			<p class="text-slate-800 text-xl text-center mt-10">{{description.trim()}}</p>
		</template>
		<template #footer>
			<div class="flex gap-4">
				<UButton color="secondary" label="Cancel" size="xl" type="button" class="cursor-pointer"
					@click="emit('close', false)" />
				<UButton :label="confirmActionMessage" :color="confirmActionButtonColor" size="xl" type="button"
					class="cursor-pointer" @click="emit('close', true)" />
			</div>
		</template>
	</UModal>
</template>

<script setup lang="ts">
const emit=defineEmits<{close: [boolean]}>();
const {title, description, confirmActionMessage, confirmActionButtonColor="neutral", admin=false, id=null, modelType=null, name=null}=defineProps<{
	title: string;
	description: string;
	confirmActionMessage: string;
	deletionAction: boolean;
	confirmActionButtonColor:
	"error"
	|"primary"
	|"secondary"
	|"success"
	|"info"
	|"warning"
	|"neutral";
	admin?: boolean;
	id?: number; modelType?: "Airport"|"Lounge"|"Terminal"|"Amenity"|"User"|"Role"|"Country"|"Subdivision"|"City", name?: string
}>();
</script>
