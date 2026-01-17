<template>
	<div
		class="space-y-6 mt-20 lg:mt-0 w-full lg:w-3/10 lg:ml-auto">
		<!-- Most Read Blogs -->
		<div>
			<div
				class="border border-default shadow-lg ring-default p-6">
				<div class="flex items-center justify-center lg:justify-start gap-2 ms-6">
					<UIcon
						name="ic:outline-remove-red-eye"
						class="text-info size-6" />
					<h3 class="font-semibold text-foreground">
						Most Read This Week
					</h3>
				</div>

				<div class="space-y-3 mt-4">
					<UCard
						:ui="{
							root: 'border-0! divide-none ring-0',
							body: 'p-0 sm:p-0 sm:py-6',
						}">
						<template #default>
							<div class="flex flex-col mt-2 mx-6 gap-10">
								<div class="flex flex-col gap-7">
									<template
										v-for="(post, index) in mostReadPosts"
										:key="index">
										<NuxtLink
											:to="post.link"
											class="group focus-visible:outline-2 focus-visible:outline-info-600 transition-all focus-visible:bg-info-100 dark:focus-visible:bg-info-500/20 duration-200 ease-in-out">
											<div
												class="flex items-start gap-3 cursor-pointer group-hover:bg-info/5 transition-all duration-200 ease-in-out">
												<span
													class="text-2xl font-bold text-muted-foreground/50 group-hover:text-info group-focus:text-info transition-all duration-200 ease-in-out">
													{{ index + 1 }}
												</span>
												<div class="flex-1">
													<p
														class="text-sm font-medium group-hover:text-info group-focus:text-info line-clamp-2 transition-all duration-200 ease-in-out">
														{{ post.title }}
													</p>
													<p
														class="text-xs text-muted-foreground mt-1 group-hover:text-info-600 group-focus:text-info-600 transition-all duration-200 ease-in-out">
														{{ post.views }} views
													</p>
												</div>
											</div>
										</NuxtLink>
									</template>
								</div>
							</div>
						</template>
					</UCard>
				</div>
			</div>
		</div>

		<div class="bg-gray-100 dark:bg-gray-800">
			<div
				class="border border-default shadow-lg ring-default p-4">
				<h3
					class="font-semibold text-foreground dark:text-gray-200">
					Popular Tags
				</h3>

				<div class="space-y-3 mt-8">
					<UCard
						:ui="{
							root: 'border-0! divide-none ring-0',
							body: 'p-0 sm:p-0 sm:py-4',
						}">
						<template #default>
							<div class="flex flex-wrap mx-2 gap-2">
								<template
									v-for="(tag, index) in tagCloud"
									:key="index">
									<UBadge
										color="info"
										variant="outline"
										class="rounded-full font-bold"
										>#{{ tag }}</UBadge
									>
								</template>
							</div>
						</template>
					</UCard>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type MostReadPostsType = {
	title: string;
	views: string;
	link: string;
};
type ReviewSummaryType = {
	scores: Array<{
		label: string;
		value: number;
		color: string;
	}>;
};

type MostMentionedAmenitiesType = {
	name: string;
	value: number;
};

const mostMentionedAmenties: Ref<
	Array<MostMentionedAmenitiesType>
> = ref([
	{ name: "High-Speed WiFi", value: 85 },
	{ name: "Food Quality", value: 78 },
	{ name: "Quiet Zones", value: 62 },
	{ name: "Shower Facilities", value: 54 },
]);

const mostReadPosts: Array<MostReadPostsType> = [
	{
		title: "Best Credit Cards for Lounge Access 2024",
		views: "12.4K",
		link: "#",
	},
	{
		title: "Priority Pass vs. Lounge Key: Which Is Better?",
		views: "9.8K",
		link: "#",
	},
	{
		title: "Top 10 Airport Lounges in the World",
		views: "8.2K",
		link: "#",
	},
	{
		title: "How to Sleep Comfortably in Any Lounge",
		views: "7.5K",
		link: "#",
	},
	{
		title: "Airport Fast Track: Is It Worth the Money?",
		views: "6.1K",
		link: "#",
	},
];

const tagCloud: Array<string> = [
	"Priority Pass",
	"Business Class",
	"Showers",
	"Free WiFi",
	"Food Quality",
	"Sleeping Pods",
	"Quiet Zones",
	"Family Friendly",
	"24/7 Access",
	"Spa Services",
];
</script>

<style scoped></style>
