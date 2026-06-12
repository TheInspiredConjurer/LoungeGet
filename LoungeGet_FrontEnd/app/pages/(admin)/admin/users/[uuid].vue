<template>
	<section :id="`Profile Information of ${fullName}`">
		<UCard :ui="{ root: 'min-h-full' }">
			<template #header>
				<div class="flex flex-col items-center gap-8">
					<UAvatar
						:src="mockUser.avatar"
						size="3xl"
						class="size-40 ring-info ring-2"
						:alt="`Profile Picture of ${fullName}`" />
					<div class="w-full text-center space-y-2">
						<h1 class="text-4xl font-bold">
							{{ fullName }}
						</h1>

						<h2 class="text-xl font-medium">
							{{ mockUser.username }}
						</h2>
						<span class="flex justify-center gap-2">
							<p>{{ mockUser.country }}</p>
							• Joined
							<p>{{ mockUser.createdAt }}</p>
						</span>

						<div class="flex gap-2">
							<UBadge>{{ mockUser.status }}</UBadge>
							<UBadge>
								Email
								{{ mockUser.isEmailVerified ? "✔" : "✖" }}
							</UBadge>
							<UBadge>
								Phone
								{{ mockUser.isPhoneVerified ? "✔" : "✖" }}
							</UBadge>
						</div>
					</div>
				</div>
			</template>
		</UCard>

		<!-- Stats -->
		<div class="grid grid-cols-3 gap-4">
			<UCard
				v-for="stat in [
					{ label: 'Blogs', value: mockStats.blogs },
					{ label: 'Reviews', value: mockStats.reviews },
					{ label: 'Reports', value: mockStats.reports },
				]"
				:key="stat.label">
				<div>
					<p class="text-2xl font-bold">{{ stat.value }}</p>
					<p class="text-sm">{{ stat.label }}</p>
				</div>
			</UCard>
		</div>

		<!-- Tabs -->
		<UTabs
			:items="[
				{ label: 'Overview', slot: 'overview' },
				{ label: 'Reviews', slot: 'reviews' },
				{ label: 'Blogs', slot: 'blogs' },
				{ label: 'Activity', slot: 'activity' },
			]">
			<!-- Overview -->
			<template #overview>
				<UCard>
					<div class="grid md:grid-cols-2 gap-4">
						<div>
							<p>Name</p>
							<p>{{ fullName }}</p>
						</div>
						<div>
							<p>Email</p>
							<p>{{ mockUser.email }}</p>
						</div>
					</div>
				</UCard>
			</template>

			<!-- Reviews -->
			<template #reviews>
				<UCard>
					<table class="w-full">
						<tr
							v-for="review in mockReviews"
							:key="review.id">
							<td>{{ review.lounge }}</td>
							<td>{{ review.rating }} ⭐</td>
							<td>{{ review.date }}</td>
						</tr>
					</table>
				</UCard>
			</template>

			<!-- Blogs -->
			<template #blogs>
				<UCard>
					<div v-for="blog in mockBlogs" :key="blog.id">
						{{ blog.title }} - {{ blog.status }}
					</div>
				</UCard>
			</template>

			<!-- Activity -->
			<template #activity>
				<UCard>
					<div v-for="item in mockActivity" :key="item.id">
						{{ item.text }} - {{ item.time }}
					</div>
				</UCard>
			</template>
		</UTabs>
	</section>
</template>

<script setup lang="ts">
import { DUMMY_USER_DATA } from "~~/data/dummy-data";
type User = {
	id: number;
	uuid: string;
	createdAt: string;
	lastActiveAt: string;
	username: string;
	first_name: string;
	middle_name: string | null;
	last_name: string;
	email: string;
	phone_number: string;
	role: "ADMIN" | "USER";
	status: "ACTIVE" | "INACTIVE";
	country: string;
	isEmailVerified: boolean;
	isPhoneVerified: boolean;
	avatar: string;
	totalBlogs: number;
	totalReviews: number;
	reportCount: number;
};

const route = useRoute();

const uuid = computed(() =>
	String(route.params.uuid || ""),
);

const mockUser = DUMMY_USER_DATA.filter(
	(u) => u.uuid === uuid.value,
)[0] as User;

definePageMeta({ layout: "admin-facing" });

// const mockUser = {
// 	name: "James Rutherford",
// 	username: "jamesruth",
// 	email: "james.rutherford@email.com",
// 	phone: "+1 (555) 234-8901",
// 	country: "United States",
// 	role: "Member",
// 	status: "Active",
// 	joinedDate: "Mar 12, 2024",
// 	emailVerified: true,
// 	phoneVerified: false,
// 	avatar: "",
// };
const fullName: ComputedRef<string> = computed(
	() =>
		`${mockUser.first_name ?? ""} ${mockUser.middle_name ?? ""} ${mockUser.last_name ?? ""}`,
);

useSeoMeta({ title: () => `Profile - ${fullName.value}` });

const mockStats = { blogs: 22, reviews: 66, reports: 3 };

const mockReviews = [
	{
		id: 1,
		lounge: "Emirates First Class Lounge – DXB",
		rating: 5,
		date: "Jan 15, 2025",
		flagged: false,
	},
	{
		id: 2,
		lounge: "United Polaris Lounge – ORD",
		rating: 4,
		date: "Dec 28, 2024",
		flagged: true,
	},
];

const mockBlogs = [
	{
		id: 1,
		title: "Top 10 Airport Lounges",
		status: "Published",
		date: "Jan 20, 2025",
	},
	{
		id: 2,
		title: "Travel Packing Guide",
		status: "Draft",
		date: "Jan 28, 2025",
	},
];

const mockActivity = [
	{
		id: 1,
		type: "review",
		text: "Posted a review",
		time: "2 hours ago",
	},
	{
		id: 2,
		type: "login",
		text: "Logged in",
		time: "6 hours ago",
	},
];

const initials = computed(() =>
	fullName.value
		.split(" ")
		.map((n) => n[0])
		.join(""),
);
</script>
