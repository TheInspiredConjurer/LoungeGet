<template>
	<ClientOnly>
	<div
		class="relative"
		:style="{ width: size + 'px', height: size + 'px' }">
		<Doughnut :data="chartData" :options="chartOptions" />
		<div
			class="absolute inset-0 flex flex-col items-center justify-center select-none">
      <span class="text-2xl flex items-center gap-1 font-bold">
      <p>{{ value }}</p>
      <span v-if="plusIcon">+</span>
      </span>
			<p class="text-sm text-gray-600 dark:text-gray-400">{{ label }}</p>
		</div>
	</div>
	</ClientOnly>
</template>

<script setup lang="ts">
import { computed } from "vue";
import { Doughnut } from "vue-chartjs";
import {
	Chart as ChartJS,
	ArcElement,
	Tooltip,
} from "chart.js";

ChartJS.register(ArcElement, Tooltip);

const props = defineProps({
	value: { type: Number, required: true }, // e.g. 1000
	max: { type: Number, default: 1500 },
	size: { type: Number, default: 300 },
	color: { type: String, default: "#41B883" },
	bgColor: { type: String, default: "#e5e7eb" },
  label: {type: String, default: "Customers"},
  plusIcon: {type: Boolean, default: false},
});

const percent = computed(() =>
	Math.min(100, (props.value / props.max) * 100)
);

const chartData = computed(() => ({
	datasets: [
		{
			data: [100 - percent.value, percent.value],
			backgroundColor: [props.bgColor, props.color],
			borderWidth: 0,
			cutout: "75%", // thickness of ring
		},
	],
}));

const chartOptions = {
	responsive: true,
	maintainAspectRatio: true,
	rotation: -45 * (Math.PI / 180),
	plugins: {
		tooltip: { enabled: false },
		legend: { display: false },
	},
};
</script>
