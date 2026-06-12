<template>
	<div
		class="flex flex-wrap items-center gap-1 border-b border-gray-200 dark:border-gray-800 pb-2 mb-3">
		<!-- TEXT FORMAT -->
		<div class="flex items-center gap-1">
			<UButton
				icon="i-lucide-bold"
				variant="subtle"
				size="sm"
				:color="
					editor.isActive('bold') ? 'info' : 'neutral'
				"
				@click="
					editor.chain().focus().toggleBold().run()
				" />

			<UButton
				icon="i-lucide-italic"
				variant="subtle"
				size="sm"
				:color="
					editor.isActive('italic') ? 'info' : 'neutral'
				"
				@click="
					editor.chain().focus().toggleItalic().run()
				" />
		</div>

		<UDivider orientation="vertical" class="h-6 mx-1" />

		<!-- HEADINGS -->
		<div class="flex items-center gap-1">
			<UButton
				label="H1"
				variant="subtle"
				size="sm"
				:color="
					editor.isActive('heading', { level: 1 })
						? 'info'
						: 'neutral'
				"
				@click="
					editor
						.chain()
						.focus()
						.toggleHeading({ level: 1 })
						.run()
				" />

			<UButton
				label="H2"
				variant="subtle"
				size="sm"
				:color="
					editor.isActive('heading', { level: 2 })
						? 'info'
						: 'neutral'
				"
				@click="
					editor
						.chain()
						.focus()
						.toggleHeading({ level: 2 })
						.run()
				" />
		</div>

		<UDivider orientation="vertical" class="h-6 mx-1" />

		<!-- LISTS -->
		<div class="flex items-center gap-1">
			<UButton
				icon="i-lucide-list"
				variant="subtle"
				size="sm"
				:color="
					editor.isActive('bulletList')
						? 'info'
						: 'neutral'
				"
				@click="
					editor.chain().focus().toggleBulletList().run()
				" />

			<UButton
				icon="i-lucide-list-ordered"
				variant="subtle"
				size="sm"
				:color="
					editor.isActive('orderedList')
						? 'info'
						: 'neutral'
				"
				@click="
					editor.chain().focus().toggleOrderedList().run()
				" />
		</div>

		<UDivider orientation="vertical" class="h-6 mx-1" />

		<!-- CLEAR -->
		<UButton
			icon="i-lucide-eraser"
			variant="subtle"
			size="sm"
			color="neutral"
			@click="
				editor
					.chain()
					.focus()
					.unsetAllMarks()
					.clearNodes()
					.run()
			" />
	</div>
</template>

<script setup lang="ts">
defineProps<{ editor: any }>();
</script>
