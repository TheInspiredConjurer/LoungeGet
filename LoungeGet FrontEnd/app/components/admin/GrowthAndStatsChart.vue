<template>
	<div class="mt-4 flex flex-col xl:flex-row gap-6">
		<section
			id="main-growth-chart"
			class="w-full xl:w-6/10">
			<div>
				<UCard class="h-[420px]">
					<!-- Header -->
					<div
						class="mb-6 flex items-center justify-between gap-60">
						<div>
							<h3
								class="text-lg font-semibold text-slate-900 dark:text-white">
								Platform Growth
							</h3>
							<p
								class="text-sm text-slate-500 dark:text-slate-400">
								Track key growth metrics over time
							</p>
						</div>

						<!-- Metric Selector -->
						<div class="flex gap-2">
							<UButton
								v-for="metric in [
									'reviews',
									'lounges',
									'users',
								]"
								:key="metric"
								size="sm"
								variant="outline"
								:color="
									selectedMetric === metric
										? 'info'
										: 'neutral'
								"
								@click="selectedMetric = metric as any">
								{{
									metric.charAt(0).toUpperCase() +
									metric.slice(1)
								}}
							</UButton>
						</div>
					</div>

					
					<!-- Chart -->
					<div class="h-[300px]">
						<Chart
							type="line"
							:data="growthStatsData"
							:options="growthChartOptions" />
					</div>
				</UCard>
			</div>
		</section>
		<section
			id="reviews-breakdown-chart"
			class="w-full xl:w-4/10">
			<UCard class="h-[420px]">
				<!-- Header -->
				<div class="mb-6">
					<h3
						class="text-lg font-semibold text-slate-900 dark:text-white">
						Reviews Breakdown
					</h3>
					<p
						class="text-sm text-slate-500 dark:text-slate-400">
						Distribution of ratings across all lounges
					</p>
				</div>

				<!-- Chart -->
				<div class="h-[300px]">
					<Chart
						type="bar"
						:data="reviewsChartData"
						:options="reviewChartOptions" />
				</div>
			</UCard>
		</section>
	</div>
</template>

<script setup lang="ts">
import {
	Chart as ChartJS,
	LineElement,
	BarElement,
	CategoryScale,
	LinearScale,
	PointElement,
	Tooltip,
	Filler,
} from "chart.js";
import type { ChartData, ChartOptions } from "chart.js";
import { Chart } from "vue-chartjs";

ChartJS.register(
	LineElement,
	BarElement,
	CategoryScale,
	LinearScale,
	PointElement,
	Tooltip,
	Filler,
);

const colorMode = useColorMode();

type MetricKey = "reviews" | "lounges" | "users";

const selectedMetric = ref<MetricKey>("reviews");

const labels = [
	"Jan",
	"Feb",
	"Mar",
	"Apr",
	"May",
	"Jun",
	"Jul",
	"Aug",
	"Sep",
	"Oct",
	"Nov",
	"Dec",
];

const metricData: Record<MetricKey, number[]> = {
	reviews: [
		120, 180, 260, 340, 420, 510, 640, 720, 810, 930, 1050,
		1180,
	],
	lounges: [12, 18, 22, 30, 36, 42, 50, 58, 64, 70, 76, 82],
	users: [
		800, 1200, 1800, 2600, 3500, 4600, 6200, 7900, 9800,
		12000, 14500, 17300,
	],
};

const growthStatsData = computed<ChartData<"line">>(() => ({
	labels,
	datasets: [
		{
			label: "Growth",
			data: metricData[selectedMetric.value],
			borderColor: "rgb(59, 130, 246)", // info / blue
			backgroundColor: "rgba(59, 130, 246, 0.2)",
			fill: true,
			tension: 0.45,
			pointRadius: 4,
			pointHoverRadius: 6,
		},
	],
}));

const growthChartOptions = computed(() => {
	const isDark = colorMode.value === "dark";

	return {
		responsive: true,
		maintainAspectRatio: false,

		plugins: {
			legend: { display: false },
			tooltip: {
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
					font: { weight: 500 },
				},
			},
			y: {
				grid: { color: isDark ? "#1e293b" : "#e5e7eb" },
				ticks: {
					color: isDark ? "#cbd5f5" : "#334155",
					font: { weight: 500 },
				},
			},
		},
	} satisfies ChartOptions<"line">;
});

const reviewsChartData = computed<ChartData<"bar">>(() => ({
	labels: ["5★", "4★", "3★", "2★", "1★"],
	datasets: [
		{
			label: "Reviews",
			data: [62, 21, 9, 5, 3], // percentages
			backgroundColor: [
				"rgba(34, 197, 94, 0.8)", // green
				"rgba(59, 130, 246, 0.8)", // blue
				"rgba(234, 179, 8, 0.8)", // yellow
				"rgba(249, 115, 22, 0.8)", // orange
				"rgba(239, 68, 68, 0.8)", // red
			],
			borderRadius: 6,
			barThickness: 24,
		},
	],
}));

const reviewChartOptions = computed(() => {
	const isDark = colorMode.value === "dark";

	return {
		responsive: true,
		maintainAspectRatio: false,
		plugins: {
			legend: { display: false },
			tooltip: {
				callbacks: {
					label: (ctx) => `${ctx.raw}% of reviews`,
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
