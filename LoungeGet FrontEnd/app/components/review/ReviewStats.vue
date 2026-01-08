<template>
	<div class="flex flex-col gap-4 md:items-end">
		<UCard
			:ui="{
				root: 'bg-card/80 backdrop-blur-sm border border-info-600/30 w-full max-w-sm p-6 space-y-4',
				header: 'flex items-center gap-4',
				body: '',
				footer: '',
			}">
			<template #header>
				<div class="flex items-center gap-4">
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
				<div class="flex items-center gap-4">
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
				<div class="flex items-center gap-4">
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
		<!-- <Card class="bg-card/80 backdrop-blur-sm border-border/50 w-full max-w-sm">
                <CardContent class="p-6 space-y-4">
                  <div class="flex items-center gap-4">
                    <div class="flex -space-x-3">
                      {[1, 2, 3, 4].map((i) => (
                        <Avatar key={i} class="h-10 w-10 border-2 border-background">
                          <AvatarFallback class="bg-primary/20 text-primary text-xs">
                            {String.fromCharCode(64 + i)}
                          </AvatarFallback>
                        </Avatar>
                      ))}
                    </div>
                    <div>
                      <p class="text-2xl font-bold text-foreground">12,000+</p>
                      <p class="text-sm text-muted-foreground">Reviews</p>
                    </div>
                  </div>
                  <div class="flex items-center gap-4">
                    <div class="flex items-center justify-center h-10 w-10 rounded-full bg-amber-500/20">
                      <Star class="h-5 w-5 fill-amber-400 text-amber-400" />
                    </div>
                    <div>
                      <p class="text-2xl font-bold text-foreground">4.6</p>
                      <p class="text-sm text-muted-foreground">Avg Rating</p>
                    </div>
                  </div>
                  <div class="flex items-center gap-4">
                    <div class="flex items-center justify-center h-10 w-10 rounded-full bg-primary/20">
                      <Sparkles class="h-5 w-5 text-primary" />
                    </div>
                    <div>
                      <p class="text-2xl font-bold text-foreground">180+</p>
                      <p class="text-sm text-muted-foreground">Airports Covered</p>
                    </div>
                  </div>
                </CardContent>
              </Card> -->
	</div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
