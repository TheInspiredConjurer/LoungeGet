<template>
	<div class="flex flex-col gap-4 md:items-end">
		<UCard
			:ui="{
				root: 'bg-card/80 backdrop-blur-sm border border-info-600/30 divide-none md:w-full px-2 py-4 space-y-4',
				header: 'flex justify-center items-center gap-20',
				body: '',
				footer: '',
			}">
			<template #header>
				<div class="flex items-center gap-4 sm:gap-16 md:gap-8 lg:gap-20 xl:gap-8">
					<UAvatarGroup
						size="xl"
						:ui="{
							root: '-space-x-3',
							base: 'border-none',
						}">
						<UAvatar
							:ui="{
								root: 'bg-info/20 dark:bg-info/30 ring-0!',
								fallback:
									'text-blue-700 dark:text-gray-200 text-md font-bold',
							}"
							text="A"
							size="xl" />
						<UAvatar
							:ui="{
								root: 'bg-info/20 dark:bg-info/30 ring-0!',
								fallback:
									'text-blue-700 dark:text-gray-200 text-md font-bold ',
							}"
							text="B"
							size="xl" />
						<UAvatar
							:ui="{
								root: 'bg-info/20 dark:bg-info/30 ring-0!',
								fallback:
									'text-blue-700 dark:text-gray-200 text-md font-bold',
							}"
							text="C"
							size="xl" />
						<UAvatar
							:ui="{
								root: 'bg-info/20 dark:bg-info/30 ring-0!',
								fallback:
									'text-blue-700 dark:text-gray-200 text-md font-bold',
							}"
							text="D"
							size="xl" />
					</UAvatarGroup>
					<div>
						<p class="text-2xl font-bold text-foreground">
							12,000+
						</p>
						<p class="text-sm text-muted">Reviews</p>
					</div>
				</div>
			</template>

			<template #default>
				<div class="flex justify-center md:justify-start items-center gap-4">
					<div
						class="flex items-center justify-center h-10 w-10 rounded-full bg-amber-500/20">
						<UIcon
							name="material-symbols:kid-star-sharp"
							class="size-5 text-amber-400" />
					</div>
					<div>
						<p class="text-2xl font-bold text-foreground">
							4.6
						</p>
						<p class="text-sm text-muted">Avg Rating</p>
					</div>
				</div>
			</template>

			<template #footer>
				<div class="flex justify-center md:justify-start items-center gap-4">
					<div
						class="flex items-center justify-center h-10 w-10 rounded-full bg-info/20">
						<UIcon
							name="material-symbols:plane-contrails"
							class="size-5 text-foreground" />
					</div>
					<div>
						<p class="text-2xl font-bold text-foreground">
							180+
						</p>
						<p class="text-sm text-muted">Airports Covered</p>
					</div>
				</div>
			</template>
		</UCard>
		
	</div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
