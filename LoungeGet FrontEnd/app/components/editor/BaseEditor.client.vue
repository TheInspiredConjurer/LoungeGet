<template>
	<div
		class="border border-gray-200 dark:border-gray-800 focus-within:ring-2 focus-within:ring-info rounded-xl bg-white dark:bg-gray-900 shadow-sm">
		<!-- Toolbar -->
		<div class="px-3 pt-3">
			<EditorToolbar v-if="editor" :editor="editor" />
		</div>

		<!-- Content -->
		<div class="px-4 pb-4">
			<EditorContent
				v-if="editor"
				:editor="editor"
				class="editor-content prose dark:prose-invert max-w-none focus:outline-none" />
		</div>
	</div>
</template>

<script setup lang="ts">
import { useEditor, EditorContent } from "@tiptap/vue-3";
import StarterKit from "@tiptap/starter-kit";
import Placeholder from "@tiptap/extension-placeholder";

const modelValue = defineModel<any>(); // JSON document

const props = defineProps<{
	extensions?: any[];
	placeholder?: string;
}>();

const editor = useEditor({
	content: modelValue.value ?? { type: "doc", content: [] },

	extensions: [
		StarterKit,
		Placeholder.configure({
			placeholder:
				props.placeholder ?? "placeholder here...",
		}),
		...(props.extensions ?? []),
	],

	immediatelyRender: false, // REQUIRED for Nuxt

	onUpdate({ editor }) {
		modelValue.value = editor.getJSON();
	},
} as Parameters<typeof useEditor>[0]);
</script>

<style scoped>
.editor-content {
	min-height: 100vh;
	cursor: text;
}

/* Headings */
.editor-content h1 {
	font-size: 1.5rem;
	font-weight: 700;
}

.editor-content h2 {
	font-size: 1.25rem;
	font-weight: 600;
}

/* Paragraph */
.editor-content p {
	margin: 0.5rem 0;
}

/* Lists */
.editor-content ul {
	list-style-type: disc;
	padding-left: 1.5rem;
}

.editor-content ol {
	list-style-type: decimal;
	padding-left: 1.5rem;
}
</style>
