<template>
	<div class="w-full max-w-3xl mx-auto">
		<div class="bg-white p-2 rounded-xl">
			<UInput
				v-model="searchValue"
				placeholder="Search by airport name, city, or code (e.g., JFK, London, LAX)..."
				icon="material-symbols:search"
				variant="none"
				:ui="{
					root: 'size-full font-medium text-muted-foreground',
					base: 'text-xl',
					leading: 'text-xl',
					trailing: 'text-xl pe-0',
				}">
				<template #trailing>
					<UButton
						color="info"
						variant="ghost"
						icon="i-lucide-circle-x"
						aria-label="Clear input"
						@click="searchValue = ''"
						class="outline-none focus-visible:ring-0 focus-visible:ring-offset-0 py-1"
						v-if="searchValue?.length" />
					<UButton class="py-2" color="info" v-else>
						Search
					</UButton>
				</template>
			</UInput>
		</div>
	</div>
</template>

<script setup lang="ts">
const searchValue = ref("");
</script>

<style scoped></style>
