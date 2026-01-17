<template>
	<div class="mt-20 container mx-auto px-14 py-16 md:py-24">
		<div class="space-y-4 mb-12">
			<h2
				class="text-center lg:text-start text-3xl md:text-4xl font-bold text-foreground">
				See what our customers have to say
			</h2>
		</div>

		<UPageColumns>
			<UPageCard
				v-for="(testimonial, index) in testimonials"
				:key="index"
				variant="subtle"
				:description="testimonial.quote"
				:ui="{
					description:
						'before:content-[open-quote] after:content-[close-quote]',
				}">
				<template #footer>
					<UUser v-bind="testimonial.user" size="xl" />
				</template>
			</UPageCard>
		</UPageColumns>

		<div class="text-center mt-12">
			<UButton
				color="info"
				size="lg"
				variant="outline"
				aria-label="See All Testimonials of LounGet"
				to="#"
				class="focus-visible:ring-0 focus-visible:ring-offset-0 focus-visible:bg-info/10 dark:focus-visible:bg-info/30 p-5">
				See All Testimonials
			</UButton>
		</div>
	</div>
</template>

<script setup lang="ts">
const testimonials = ref([
	{
		user: {
			name: "Emily Rogers",
			description: "Frequent Flyer & Corporate Consultant",
			avatar: {
				src: "https://randomuser.me/api/portraits/women/68.jpg",
				alt: "Emily Rogers",
			},
		},
		quote:
			"LoungeGet helped me discover lounges I didn’t even know existed at Pearson. Booking was quick and the reviews were spot on.",
	},
	{
		user: {
			name: "Rahul Menon",
			description: "Tech Startup Founder",
			avatar: {
				src: "https://randomuser.me/api/portraits/men/75.jpg",
				alt: "Rahul Menon",
			},
		},
		quote:
			"I travel weekly for work, and LoungeGet has become my go-to tool. The amenity filters are incredibly helpful.",
	},
	{
		user: {
			name: "Sofia Almeida",
			description: "Travel Blogger & Content Creator",
			avatar: {
				src: "https://randomuser.me/api/portraits/women/12.jpg",
				alt: "Sofia Almeida",
			},
		},
		quote:
			"Perfect for long layovers. The community reviews feel authentic and extremely helpful.",
	},
	{
		user: {
			name: "Marcus Hayes",
			description: "Financial Analyst",
			avatar: {
				src: "https://randomuser.me/api/portraits/men/52.jpg",
				alt: "Marcus Hayes",
			},
		},
		quote:
			"The interface is clean and fast. LoungeGet made finding a quiet spot before my flight effortless.",
	},
	{
		user: {
			name: "Aya Nakamura",
			description: "Travel Photographer",
			avatar: {
				src: "https://randomuser.me/api/portraits/women/9.jpg",
				alt: "Aya Nakamura",
			},
		},
		quote:
			"I appreciate how clearly LoungeGet lists access rules. No more guessing which lounges I can enter.",
	},
	{
		user: {
			name: "Daniel Thompson",
			description: "Journalist & Travel Columnist",
			avatar: {
				src: "https://randomuser.me/api/portraits/men/44.jpg",
				alt: "Daniel Thompson",
			},
		},
		quote:
			"The blogs and personal travel stories are a great touch. It feels like a real community.",
	},
	{
		user: {
			name: "Carmen López",
			description: "Lifestyle Influencer",
			avatar: {
				src: "https://randomuser.me/api/portraits/women/33.jpg",
				alt: "Carmen López",
			},
		},
		quote:
			"Found my new favorite lounge thanks to LoungeGet! The user photos were especially useful.",
	},
	{
		user: {
			name: "Jason Park",
			description: "Business Consultant",
			avatar: {
				src: "https://randomuser.me/api/portraits/men/23.jpg",
				alt: "Jason Park",
			},
		},
		quote:
			"Booking a lounge is now a two-minute task. Love the simplicity.",
	},
	{
		user: {
			name: "Amira Hassan",
			description: "Aviation Enthusiast & Travel Vlogger",
			avatar: {
				src: "https://randomuser.me/api/portraits/women/25.jpg",
				alt: "Amira Hassan",
			},
		},
		quote:
			"The terminal maps are incredibly helpful. Found my lounge without wandering around.",
	},
	{
		user: {
			name: "Luca Bernardi",
			description: "Product Designer",
			avatar: {
				src: "https://randomuser.me/api/portraits/men/28.jpg",
				alt: "Luca Bernardi",
			},
		},
		quote:
			"Posting reviews was easy, and I enjoyed the feedback from other travelers.",
	},
	{
		user: {
			name: "Hannah Williams",
			description: "Family Travel Blogger",
			avatar: {
				src: "https://randomuser.me/api/portraits/women/55.jpg",
				alt: "Hannah Williams",
			},
		},
		quote:
			"As a parent, amenities like showers and kids’ areas matter. LoungeGet shows them clearly."
	},
	{
		user: {
			name: "Gerald Müller",
			description: "Airline Operations Manager",
			avatar: {
				src: "https://randomuser.me/api/portraits/men/11.jpg",
				alt: "Gerald Müller",
			},
		},
		quote:
			"Reliable details and a strong travel community. It’s now essential for my long-haul trips."
	},
]);
</script>

<style scoped></style>
