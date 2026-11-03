<template>
	<UModal
		:dismissible="false"
		:title=title
		:description="description"
		:close="{ onClick: () => emit('close', false) }"
		:ui="{
			content: 'bg-slate-100 dark:bg-slate-200',
			header: 'justify-center',
			body: 'text-center',
			footer: 'justify-center',
		}">
		<!-- <template #header>
			<h1 class="text-slate-800 font-bold text-xl">
				Confirm SignOut
			</h1>
		</template>
		<template #body>
			<p class="font-medium text-gray-950">
				Are you sure you want to sign out of LounGet?
			</p>
		</template> -->
		<template #footer>
			<div class="flex gap-4">
				<UButton
					color="secondary"
					label="Cancel"
					size="xl"
					type="button"
					class="cursor-pointer"
					@click="emit('close', false)" />
				<UButton
					label="Log Out"
					:color="confirmActionButtonColor"
					size="xl"
					type="button"
					class="cursor-pointer"
					@click="emit('close', true)" />
			</div>
		</template>
	</UModal>
</template>

<script setup lang="ts">
import {string} from 'zod';

const emit=defineEmits<{close: [boolean]}>();
const {title, description, headerText, bodyText, confirmActionButton, confirmActionMessage, confirmActionButtonColor}=defineProps({title: String, description: String, headerText: String, bodyText: String, confirmActionButton: String, confirmActionMessage: String, confirmActionButtonColor: String });
</script>
