<template>
	<div class="py-12">
		<div class="container mx-auto px-4">
			<h2
				class="text-2xl md:text-3xl font-bold text-foreground mb-8 flex justify-center lg:justify-start items-center gap-2">
				<UIcon
					name="tabler:sparkles"
					class="size-6 text-info" />
				Community Picks
			</h2>
			<div
				class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 mx-auto">
				<template
					v-for="(pick, index) in communityPicks"
					:key="index">
					<NuxtLink
						:to="pick.link"
						class="hover:outline-2 hover:outline-info focus-visible:outline-2 focus-visible:outline-info group transition-all duration-50 ease-in-out">
						<UCard
							:ui="{
								root: 'group-hover:shadow-lg group-hover:bg-info/10 transition-all duration-200 ease-in-out group-focus:bg-info/10',
								header: 'border-b-0',
								body: 'border-b-0 p-6',
							}">
							<template #header>
								<div
									class="mx-auto size-16 rounded-full bg-info/10 flex items-center justify-center group-hover:bg-info/20 group-focus:bg-info/20 transition-colors">
									<UIcon
										:name="pick.icon"
										class="size-8 text-info" />
								</div>
							</template>
							<template #default>
								<h3
									class="font-semibold text-foreground text-center group-hover:text-info group-focus:text-info transition-colors duration-200 ease-in-out">
									{{ pick.title }}
								</h3>
								<p
									class="text-sm text-muted-foreground text-center group-hover:text-info/60 group-focus:text-info/60 transition-colors duration-200 ease-in-out">
									{{ pick.lounge }}
								</p>
							</template>
						</UCard>
					</NuxtLink>
				</template>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
type CommunityPicksType = {
	title: string;
	lounge: string;
	icon: string;
	link: string;
};

const communityPicks: CommunityPicksType[] = [
	{
		title: "Best Quiet Lounge",
		lounge: "Cathay Pacific The Pier",
		icon: "material-symbols:volume-up-outline",
		link: "#",
	},
	{
		title: "Best Business Lounge",
		lounge: "United Polaris",
		icon: "material-symbols:android-wifi-4-bar",
		link: "#",
	},
	{
		title: "Best Food & Dining",
		lounge: "Turkish Airlines CIP",
		icon: "line-md:coffee-filled-loop",
		link: "#",
	},
	{
		title: "Best Overnight Lounge",
		lounge: "Emirates First DXB",
		icon: "material-symbols:star-outline",
		link: "#",
	},
];
</script>

<style scoped></style>
