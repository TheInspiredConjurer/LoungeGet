<template>
   <UPageCTA
    title="Upgrade Your Journey Before It Begins."
    description="Explore curated airport lounges, amenities, and traveler insights effortlessly."
    variant="soft"
    :links=links
    />
</template>

<script setup lang="ts">
import type { ButtonProps } from '@nuxt/ui';

const links:ButtonProps[] = [
  {
    label: 'Get started',
    color: 'info',
    to: '/login',
    class: 'text-xl dark:text-white p-6 lg:p-4',
  },
  {
    label: 'Learn more',
    color: 'info',
    variant: 'subtle',
    to: '/about-us',
    trailingIcon: 'i-lucide-arrow-right',
    class: 'text-xl dark:text-white p-4',
  }
]
</script>
