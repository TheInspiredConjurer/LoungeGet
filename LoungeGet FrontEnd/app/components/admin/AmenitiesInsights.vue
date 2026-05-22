<template>
	<div class="flex flex-col xl:flex-row gap-6 mt-4">
		<section
			id="amenities-insights-chart"
			class="w-full xl:w-1/2">
			<UCard class="h-105">
				<div class="mb-6">
					<h3
						class="text-lg font-semibold text-slate-900 dark:text-white">
						Amenities Insights
					</h3>
					<p
						class="text-sm text-slate-500 dark:text-slate-400">
						Most common amenities across airport lounges
					</p>
				</div>

				<!-- Chart -->
				<div class="h-75">
					<Chart
						type="bar"
						:data="chartData"
						:options="chartOptions" />
				</div>
			</UCard>
		</section>
		<section
			id="missing-amenities-alerts"
			class="w-full xl:w-1/2">
			<UCard class="h-105 overflow-y-scroll">
				<!-- Header -->
				<div class="mb-6">
					<h3
						class="text-lg font-semibold text-slate-900 dark:text-white">
						Missing Amenities
					</h3>
					<p
						class="text-sm text-slate-500 dark:text-slate-400">
						Lounges lacking key amenities and requiring
						attention
					</p>
				</div>

				<div class="space-y-11">
					<UCollapsible class="flex flex-col gap-2 w-full">
						<UButton
							label="Missing"
							color="error"
							size="xl"
							variant="subtle"
							icon="tabler:exclamation-circle"
							trailing-icon="i-lucide-chevron-right"
							:ui="{
								base: 'group',
								trailingIcon:
									'group-data-[state=open]:rotate-90 transition-transform duration-250',
							}"
							block />

						<template #content>
							<div class="space-y-1">
								<div
									class="bg-red-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-red-500">
											12
										</span>
										lounges do not offer Wi-Fi
									</h2>

									<UButton
										color="error"
										variant="subtle"
										trailing-icon="i-lucide-chevron-right">
										View
									</UButton>
								</div>
								<div
									class="bg-red-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-red-500">
											9
										</span>
										lounges lack charging points / power
										outlets
									</h2>

									<UButton
										color="error"
										variant="subtle"
										trailing-icon="i-lucide-chevron-right">
										View
									</UButton>
								</div>
								<div
									class="bg-red-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-red-500">
											7
										</span>
										lounges do not provide restroom access
									</h2>

									<UButton
										color="error"
										variant="subtle"
										trailing-icon="i-lucide-chevron-right">
										View
									</UButton>
								</div>
								<div
									class="bg-red-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-red-500">
											6
										</span>
										lounges do not offer private rooms
									</h2>

									<UButton
										color="error"
										variant="subtle"
										trailing-icon="i-lucide-chevron-right">
										View
									</UButton>
								</div>
							</div>
						</template>
					</UCollapsible>
					<UCollapsible class="flex flex-col gap-2 w-full">
						<UButton
							label="Comfort"
							size="xl"
							variant="subtle"
							icon="solar:danger-triangle-linear"
							trailing-icon="i-lucide-chevron-right"
							:ui="{
								base: 'group text-amber-600 ring ring-inset ring-amber-800/25 bg-amber-500/10 hover:bg-amber-500/15 active:bg-amber-500/15 disabled:bg-amber-500/10 aria-disabled:bg-amber-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-500',
								trailingIcon:
									'group-data-[state=open]:rotate-90 transition-transform duration-250',
							}"
							block />

						<template #content>
							<div class="space-y-1">
								<div
									class="bg-amber-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-amber-500">
											8
										</span>
										lounges do not have shower facilities
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										:ui="{
											base: 'group text-amber-500 ring ring-inset ring-amber-800/25 bg-amber-500/10 hover:bg-amber-500/15 active:bg-amber-500/15 disabled:bg-amber-500/10 aria-disabled:bg-amber-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-500',
											trailingIcon:
												'group-data-[state=open]:rotate-90 transition-transform duration-250',
										}">
										View
									</UButton>
								</div>
								<div
									class="bg-amber-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-amber-500">
											10
										</span>
										lounges lack adequate seating capacity
										during peak hours
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										:ui="{
											base: 'group text-amber-500 ring ring-inset ring-amber-800/25 bg-amber-500/10 hover:bg-amber-500/15 active:bg-amber-500/15 disabled:bg-amber-500/10 aria-disabled:bg-amber-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-500',
											trailingIcon:
												'group-data-[state=open]:rotate-90 transition-transform duration-250',
										}">
										View
									</UButton>
								</div>
								<div
									class="bg-amber-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-amber-500">
											6
										</span>
										lounges do not offer quiet or relaxation
										zones
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										:ui="{
											base: 'group text-amber-500 ring ring-inset ring-amber-800/25 bg-amber-500/10 hover:bg-amber-500/15 active:bg-amber-500/15 disabled:bg-amber-500/10 aria-disabled:bg-amber-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-500',
											trailingIcon:
												'group-data-[state=open]:rotate-90 transition-transform duration-250',
										}">
										View
									</UButton>
								</div>
								<div
									class="bg-amber-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-amber-500">
											5
										</span>
										lounges lack climate-controlled
										interiors
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										:ui="{
											base: 'group text-amber-500 ring ring-inset ring-amber-800/25 bg-amber-500/10 hover:bg-amber-500/15 active:bg-amber-500/15 disabled:bg-amber-500/10 aria-disabled:bg-amber-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-500',
											trailingIcon:
												'group-data-[state=open]:rotate-90 transition-transform duration-250',
										}">
										View
									</UButton>
								</div>
							</div>
						</template>
					</UCollapsible>
					<UCollapsible class="flex flex-col gap-2 w-full">
						<UButton
							label="Business"
							size="xl"
							variant="subtle"
							color="info"
							icon="i-lucide-monitor"
							trailing-icon="i-lucide-chevron-right"
							:ui="{
								base: 'group',
								trailingIcon:
									'group-data-[state=open]:rotate-90 transition-transform duration-250',
							}"
							block />

						<template #content>
							<div class="space-y-1">
								<div
									class="bg-blue-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-blue-500">
											11
										</span>
										lounges do not provide high-speed Wi-Fi
										zones
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										color="info"
										:ui="{
											base: 'group',
											trailingIcon:
												'group-data-[state=open]:rotate-90 transition-transform duration-250',
										}">
										View
									</UButton>
								</div>
								<div
									class="bg-blue-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-blue-500">
											9
										</span>
										lounges lack private work or meeting
										areas
									</h2>

									<UButton
										color="info"
										variant="subtle"
										trailing-icon="i-lucide-chevron-right">
										View
									</UButton>
								</div>
								<div
									class="bg-blue-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-blue-500">
											7
										</span>
										lounges do not offer printing or
										business services
									</h2>

									<UButton
										color="info"
										variant="subtle"
										trailing-icon="i-lucide-chevron-right">
										View
									</UButton>
								</div>
							</div>
						</template>
					</UCollapsible>
					<UCollapsible class="flex flex-col gap-2 w-full">
						<UButton
							label="Data"
							size="xl"
							variant="subtle"
							icon="material-symbols:receipt-long-outline"
							trailing-icon="i-lucide-chevron-right"
							:ui="{
								base: 'group text-purple-600 ring ring-inset ring-purple-800/25 bg-purple-500/10 hover:bg-purple-500/15 active:bg-purple-500/15 disabled:bg-purple-500/10 aria-disabled:bg-purple-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-purple-500',
								trailingIcon:
									'group-data-[state=open]:rotate-90 transition-transform duration-250',
							}"
							block />

						<template #content>
							<div class="space-y-1">
								<div
									class="bg-purple-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-purple-500">
											14
										</span>
										lounges have outdated amenities
										information
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										:ui="{
											base: 'group text-purple-500 ring ring-inset ring-purple-800/25 bg-purple-500/10 hover:bg-purple-500/15 active:bg-purple-500/15 disabled:bg-purple-500/10 aria-disabled:bg-purple-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-purple-500',
										}">
										View
									</UButton>
								</div>
								<div
									class="bg-purple-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-purple-500">
											9
										</span>
										lounges do not have images uploaded
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										:ui="{
											base: 'group text-purple-500 ring ring-inset ring-purple-800/25 bg-purple-500/10 hover:bg-purple-500/15 active:bg-purple-500/15 disabled:bg-purple-500/10 aria-disabled:bg-purple-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-purple-500',
										}">
										View
									</UButton>
								</div>
								<div
									class="bg-purple-100/30 p-3 flex items-center justify-between">
									<h2>
										<span
											class="font-extrabold text-purple-500">
											6
										</span>
										lounges missing operating hours
									</h2>

									<UButton
										variant="subtle"
										trailing-icon="i-lucide-chevron-right"
										:ui="{
											base: 'group text-purple-500 ring ring-inset ring-purple-800/25 bg-purple-500/10 hover:bg-purple-500/15 active:bg-purple-500/15 disabled:bg-purple-500/10 aria-disabled:bg-purple-500/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-purple-500',
										}">
										View
									</UButton>
								</div>
							</div>
						</template>
					</UCollapsible>
				</div>
			</UCard>
		</section>
	</div>
</template>

<script setup lang="ts">
import {
	Chart as ChartJS,
	BarElement,
	CategoryScale,
	LinearScale,
	Tooltip,
} from "chart.js";
import type { ChartData, ChartOptions } from "chart.js";
import { Chart } from "vue-chartjs";

ChartJS.register(
	BarElement,
	CategoryScale,
	LinearScale,
	Tooltip,
);

const colorMode = useColorMode();

const chartData = computed<ChartData<"bar">>(() => ({
	labels: [
		"Wi-Fi",
		"Food & Drinks",
		"Showers",
		"Nap Pods",
		"Business Rooms",
		"Spa Services",
	],
	datasets: [
		{
			label: "Availability",
			data: [92, 78, 41, 18, 34, 22], // % of lounges
			backgroundColor: "rgba(59, 130, 246, 0.8)", // info / blue
			borderRadius: 6,
			barThickness: 28,
		},
	],
}));

const chartOptions = computed(() => {
	const isDark = colorMode.value === "dark";

	return {
		responsive: true,
		maintainAspectRatio: false,
		layout: { padding: { bottom: 16 } },
		plugins: {
			legend: { display: false },
			tooltip: {
				callbacks: {
					label: (ctx) => `${ctx.raw}% of lounges`,
				},
				backgroundColor: isDark ? "#0f172a" : "#ffffff",
				titleColor: isDark ? "#e5e7eb" : "#020617",
				bodyColor: isDark ? "#e5e7eb" : "#020617",
				borderColor: isDark ? "#1e293b" : "#e5e7eb",
				borderWidth: 1,
			},
		},
		scales: {
			x: {
				grid: { display: false },
				ticks: {
					color: isDark ? "#cbd5f5" : "#334155",
					font: { weight: 600 },
				},
			},
			y: {
				beginAtZero: true,
				max: 100,
				ticks: {
					callback: (value) => `${value}%`,
					color: isDark ? "#cbd5f5" : "#334155",
				},
				grid: { color: isDark ? "#1e293b" : "#e5e7eb" },
			},
		},
	} satisfies ChartOptions<"bar">;
});
</script>

<style scoped></style>
