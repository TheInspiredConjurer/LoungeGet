<template>
  <BaseEditor
    v-model="modelValue"
    :extensions="extensions"
    placeholder="Write your blog content here..."
  />
</template>

<script setup lang="ts">
import BaseEditor from "./BaseEditor.client.vue";
import Link from "@tiptap/extension-link"

const modelValue = defineModel<any>()

const extensions = [
  Link.configure({
    openOnClick: false,
  }),
]
</script>