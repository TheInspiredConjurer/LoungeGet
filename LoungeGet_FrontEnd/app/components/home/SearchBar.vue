<template>
	<div class="w-full max-w-3xl mx-auto">
		<div class="bg-white p-2 rounded-xl">
			<UInput
				v-model="searchValue"
				placeholder="Search by airport name, city, or code (e.g., JFK, London, LAX)..."
				icon="material-symbols:search"
				variant="none"
				:ui="{
					root: 'size-full font-medium text-muted-foreground ps-0 lg:ps-9',
					base: 'text-xl text-black text-center lg:text-start',
					leading: 'text-xl hidden lg:flex',
					trailing:
						'text-xl pe-0 top-20 right-1/2 translate-x-1/2 lg:top-0 lg:right-0 lg:translate-0',
				}">
				<template #trailing>
					<span class="hidden lg:flex">
						<UButton
							color="info"
							variant="ghost"
							icon="i-lucide-circle-x"
							aria-label="Clear input"
							@click="
								() => {
									searchValue = '';
								}
							"
							class="outline-none focus-visible:ring-0 focus-visible:ring-offset-0 py-1"
							v-if="searchValue?.length" />
						<UButton
							:ui="{
								base: 'py-2 px-20 lg:px-2.5 dark:text-white',
							}"
							color="info"
							aria-label="Search"
							v-else>
							Search
						</UButton>
					</span>
					<span class="flex lg:hidden">
						<UButton
							color="info"
							variant="ghost"
							size="xl"
							icon="i-lucide-circle-x"
							aria-label="Clear input"
							@click="
								() => {
									searchValue = '';
								}
							"
							class="outline-none focus-visible:ring-0 focus-visible:ring-offset-0 py-1"
							v-if="searchValue?.length" />
						<UButton
							:ui="{
								base: 'py-2 px-20 lg:px-2.5',
								label: 'dark:text-white',
							}"
							color="info"
							v-else
							aria-label="Search">
							Search
						</UButton>
					</span>
				</template>
			</UInput>
		</div>
	</div>
</template>

<script setup lang="ts">
const searchValue = ref("");
</script>

<style scoped></style>
