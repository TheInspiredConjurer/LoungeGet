<template>
	<div class="py-16 md:py-24">
		<div class="container mx-auto">
			<div class="text-center mb-12">
				<span
					class="text-info font-bold text-sm uppercase tracking-wider">
					Did You Know?
				</span>
				<h2
					class="text-3xl md:text-4xl font-bold text-foreground mt-2 mb-4">
					Hidden Gems of Airport Lounges
				</h2>
				<p class="text-muted-foreground max-w-2xl mx-auto">
					Discover premium amenities you might not know
					exist
				</p>
			</div>
			<div class="grid md:grid-cols-2 gap-6 ">
				<div
					v-for="(feature, index) in featureSpotlights"
					class="group border-border/50 hover:border-info/30 transition-all duration-300 select-none">
					<div class="p-6">
						<div class="flex flex-wrap lg:flex-nowrap gap-4">
							<div
								class="hidden lg:block shrink-0 p-3 bg-info/10 rounded-xl h-fit">
								<Icon
									:name="feature.icon"
									class="size-6 text-info" />
							</div>
							<div class="space-y-2">
								<div class="flex items-center gap-3">
									<h3
										class="text-xl font-bold text-foreground">
										{{ feature.title }}
									</h3>
									<span
										class="px-2 py-0.5 bg-yellow-300/10 text-yellow-600 dark:bg-yellow-400/10 dark:text-yellow-200 text-xs font-medium rounded-full">
										{{ feature.highlight }}
									</span>
								</div>
								<p
									class="text-muted-foreground leading-relaxed">
									{{ feature.description }}
								</p>
							</div>
						</div>
					</div>
				</div>
				<!-- {featureSpotlights.map((feature) => (
              <Card 
                key={feature.title}
                className="group border-border/50 hover:border-primary/30 transition-all duration-300"
              >
                <CardContent className="p-6">
                  <div className="flex gap-4">
                    <div className="shrink-0 p-3 bg-primary/10 rounded-xl h-fit">
                      <feature.icon className="w-6 h-6 text-primary" />
                    </div>
                    <div className="space-y-2">
                      <div className="flex items-center gap-3">
                        <h3 className="text-xl font-bold text-foreground">{feature.title}</h3>
                        <span className="px-2 py-0.5 bg-accent/10 text-accent text-xs font-medium rounded-full">
                          {feature.highlight}
                        </span>
                      </div>
                      <p className="text-muted-foreground leading-relaxed">
                        {feature.description}
                      </p>
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))} -->
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const featureSpotlights = [
	{
		title: "Nap Pods",
		description:
			"Private, soundproof sleeping pods designed for travelers. Available on an hourly basis or included with premium lounge access. Perfect for long layovers or red-eye recovery.",
		icon: "material-symbols:bed",
		highlight: "2-4 hour sessions available",
	},
	{
		title: "Fast Track Lane Access",
		description:
			"Skip the security queues with dedicated fast track access. Some premium lounges include this exclusive perk, saving you up to 30 minutes at busy airports.",
		icon: "lucide:zap",
		highlight: "Save up to 30 minutes",
	},
	{
		title: "Shower Suites",
		description:
			"Full-service shower suites with premium toiletries, fluffy towels, and private changing areas. Freshen up between flights and arrive feeling rejuvenated.",
		icon: "lucide:zap",
		highlight: "Premium toiletries included",
	},
	{
		title: "Private Workspaces",
		description:
			"Dedicated offices with video conferencing equipment, soundproofing, and ergonomic seating. Ideal for taking important calls or finishing that presentation.",
		icon: "tabler:briefcase-filled",
		highlight: "Video conferencing ready",
	},
];
</script>

<style scoped></style>
