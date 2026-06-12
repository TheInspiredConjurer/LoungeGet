<template>
	<section id="lounge_add_or_edit">
		<UCard :ui="{ root: 'min-h-full' }">
			<template #header>
				<div
					:class="[
						'w-full flex flex-col lg:flex-row gap-5',
						route.meta.edit
							? 'justify-between'
							: 'justify-center',
					]">
					<h1
						:class="[
							'text-center font-semibold text-gray-900 truncate text-4xl sm:text-5xl',
							route.meta.edit
								? 'lg:text-2xl'
								: 'lg:text-5xl',
						]">
						{{
							route.meta.edit
								? "Lounge Name here"
								: "Add Lounge"
						}}
					</h1>

					<UButton
						color="error"
						size="xl"
						label="Delete"
						type="button"
						leadingIcon="material-symbols:delete-forever-outline"
						:ui="{
							base: 'justify-center lg:justify-start cursor-pointer ',
						}"
						@click="deleteLounge(2)"
						v-if="route.meta.edit" />
				</div>
			</template>

			<template #default>
				<UForm
					:schema="NewLoungeAddSchema"
					:state="NewLoungeFormData"
					@submit="handleAddNewLounge"
					ref="formRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField
						label="Lounge Name"
						name="name"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewLoungeFormData.name"
							placeholder="Enter lounge name"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Airport"
						name="airport"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelectMenu
							size="xl"
							color="info"
							:items="airports"
							v-model="NewLoungeFormData.airport"
							:loading="airportFetchStatus === 'pending'"
							label-key="name"
							:search-input="{ icon: 'i-lucide-search' }"
							placeholder="Select airport"
							class="w-full"
							@update:open="onOpen" />
					</UFormField>

					<UFormField
						label="Terminal"
						name="terminal"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelectMenu
							size="xl"
							color="info"
							:items="terminals"
							:loading="terminalFetchStatus === 'pending'"
							label-key="name"
							:search-input="{ icon: 'i-lucide-search' }"
							placeholder="Select terminal"
							class="w-full"
							@update:open="onOpen" />
					</UFormField>

					<UFormField
						label="Status"
						name="status"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelect
							:items="LoungeStatusCriteria"
							v-model="defaultLoungeStatusCriteria"
							value-key="value"
							color="info"
							size="xl"
							class="w-full"
							placeholder="Select status" />
					</UFormField>

					<UFormField
						label="Amenities"
						name="amenities"
						:ui="{
							root: 'col-span-12 lg:col-span-1 pt-0 lg:pt-6',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelectMenu
							:items="amenities"
							:loading="amenityFetchStatus === 'pending'"
							v-model="NewLoungeFormData.amenities"
							multiple
							:search-input="false"
							label-key="name"
							color="info"
							size="xl"
							class="w-full"
							placeholder="Select amenities" />

						<div class="mt-2 flex flex-wrap gap-2">
							<UButton
								v-for="amenity in NewLoungeFormData.amenities"
								:key="amenity.id"
								class="font-bold rounded-full dark:text-white"
								size="md"
								color="info"
								trailing-icon="material-symbols:close"
								@click="removeAmenity(amenity.id)">
								{{ amenity.name }}
							</UButton>
						</div>
					</UFormField>

					<UFormField label="Operating Hours" name="hours">
						<div
							class="grid grid-cols-1 sm:grid-cols-2 gap-4">
							<UFormField
								label="Open Time"
								name="hours.open"
								:ui="{
									root: 'col-span-12 lg:col-span-1',
									labelWrapper:
										'justify-center lg:justify-start',
								}">
								<UInput
									v-model="NewLoungeFormData.hours.open"
									type="time"
									size="xl"
									color="info"
									class="w-full" />
							</UFormField>

							<UFormField
								label="Close Time"
								name="hours.close"
								:ui="{
									root: 'col-span-12 lg:col-span-1',
									labelWrapper:
										'justify-center lg:justify-start',
								}">
								<UInput
									v-model="NewLoungeFormData.hours.close"
									type="time"
									size="xl"
									color="info"
									class="w-full" />
							</UFormField>
						</div>
					</UFormField>

					<UFormField
						label="Lounge Images"
						name="image"
						:ui="{
							root: 'col-span-12 lg:col-span-2',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UFileUpload
							multiple
							color="info"
							highlight
							size="xl"
							class="object-contain"
							label="Add Images Here"
							description="JPG or PNG files only; max 10MB"
							:dropzone="true"
							:interactive="true"
							v-model="NewLoungeFormData.images"
							accept="image/*" />
					</UFormField>

					<div class="col-span-12 lg:col-span-2">
						<div
							class="w-full flex flex-col lg:flex-row gap-2 lg:justify-end">
							<UButton
								:label="
									route.meta.edit ? 'Update' : 'Submit'
								"
								color="success"
								variant="solid"
								size="xl"
								type="submit"
								class="justify-center" />

							<UButton
								label="Clear"
								color="warning"
								variant="solid"
								size="xl"
								type="button"
								@click="clearAllInputs"
								class="justify-center cursor-pointer" />
						</div>
					</div>
				</UForm>
			</template>
		</UCard>
	</section>
</template>

<script setup lang="ts">
import type {
	FormSubmitEvent,
	GetItemKeys,
	GetItemValue,
	GetModelValue,
	SelectItem,
} from "@nuxt/ui";
import { LazyAdminConfirmationModal } from "#components";
type LoungeHours = { open: string; close: string };
import * as z from "zod";
import {
	DUMMY_AIRPORT_DATA,
	DUMMY_AMENITY_DATA,
	DUMMY_LOUNGE_DATA,
} from "~~/data/dummy-data";

type Airport = { id: number; name: string };
type Terminal = { id: number; name: string };
type Amenity = { id: number; name: string };

definePageMeta({
	layout: "admin-facing",
});
useSeoMeta({ title: "Add New Lounge" });

const route = useRoute();
if (route.meta.edit) {
	const id = computed(() => useRoute().params.id);

	const {
		data: lounge,
		status,
		refresh,
	} = await useLazyFetch<
		{ name: string; code: string; emoji: string }[]
	>("/api/countries.json", { immediate: false });

	useSeoMeta({
		title: () => `Editing (Insert Lounge name here)`,
	});
}

const timezones = Intl.supportedValuesOf("timeZone");
const toast = useToast();
const formRef = ref();

const MAX_FILE_SIZE = 10 * 1024 * 1024; // 10MB
const MIN_DIMENSIONS = { width: 200, height: 200 };
const MAX_DIMENSIONS = { width: 4096, height: 4096 };
const ACCEPTED_IMAGE_TYPES = [
	"image/jpeg",
	"image/jpg",
	"image/png",
];

const formatBytes = (bytes: number, decimals = 2) => {
	if (bytes === 0) return "0 Bytes";
	const k = 1024;
	const dm = decimals < 0 ? 0 : decimals;
	const sizes = [
		"Bytes",
		"KB",
		"MB",
		"GB",
		"TB",
		"PB",
		"EB",
		"ZB",
		"YB",
	];
	const i = Math.floor(Math.log(bytes) / Math.log(k));
	return (
		Number.parseFloat(
			(bytes / Math.pow(k, i)).toFixed(dm),
		) +
		" " +
		sizes[i]
	);
};

const NewLoungeAddSchema = z.object({
	name: z
		.string()
		.trim()
		.min(2, "Lounge Name must be at least 2 characters"),

	airport: z
		.object({ id: z.number(), name: z.string().min(2) })
		.optional()
		.refine((v) => v !== null, {
			message: "Please select an airport",
		}),

	terminal: z
		.object({ id: z.number(), name: z.string().min(2) })
		.optional()
		.refine((v) => v !== null, {
			message: "Please select a terminal",
		}),
	amenities: z
		.array(
			z.object({ id: z.number(), name: z.string().min(1) }),
		)
		.default([]),
	status: z.enum(["ACTIVE", "DRAFT", "INACTIVE"]),
	hours: z
		.object({
			open: z
				.string()
				.regex(
					/^([01]\d|2[0-3]):([0-5]\d)$/,
					"Invalid open time",
				),
			close: z
				.string()
				.regex(
					/^([01]\d|2[0-3]):([0-5]\d)$/,
					"Invalid close time",
				),
		})
		.refine((h) => h.open < h.close, {
			message: "Close time must be after open time",
		}),

	images: z
		.array(
			z
				.instanceof(File, {
					message: "Please select a valid image file.",
				})
				.refine((file) => file.size <= MAX_FILE_SIZE, {
					message: `The image is too large.`,
				})
				.refine(
					(file) =>
						ACCEPTED_IMAGE_TYPES.includes(file.type),
					{
						message: "Only JPG or PNG images are allowed.",
					},
				)
				.refine(
					(file) =>
						new Promise<boolean>((resolve) => {
							const img = new Image();
							const url = URL.createObjectURL(file);

							img.onload = () => {
								URL.revokeObjectURL(url);
								resolve(
									img.width >= MIN_DIMENSIONS.width &&
										img.height >= MIN_DIMENSIONS.height &&
										img.width <= MAX_DIMENSIONS.width &&
										img.height <= MAX_DIMENSIONS.height,
								);
							};

							img.onerror = () => {
								URL.revokeObjectURL(url);
								resolve(false);
							};

							img.src = url;
						}),
					{ message: "Invalid image dimensions." },
				),
		)
		.nullable()
		.optional(),
});

type NewLoungeFormInput = z.input<
	typeof NewLoungeAddSchema
>;
type NewLoungeFormOutput = z.output<
	typeof NewLoungeAddSchema
>;

const createEmptyLoungeForm = (): NewLoungeFormInput => ({
	name: "",
	airport: undefined as Airport | undefined,
	terminal: undefined as Terminal | undefined,
	status: "INACTIVE",
	amenities: [] as Amenity[],
	images: null as File[] | null,
	hours: { open: "", close: "" } as LoungeHours,
});

const LoungeStatusCriteria = ref([
	{ label: "Active", value: "ACTIVE" },
	{ label: "Draft", value: "DRAFT" },
	{ label: "Inactive", value: "INACTIVE" },
] satisfies SelectItem[]);

const defaultLoungeStatusCriteria = ref<
	"ACTIVE" | "DRAFT" | "INACTIVE"
>("INACTIVE");

const NewLoungeFormData: Ref<NewLoungeFormInput> = ref(
	createEmptyLoungeForm(),
);

async function handleAddNewLounge(
	event: FormSubmitEvent<NewLoungeFormOutput>,
) {
	console.log(event.data);
	toast.add({
		title: "Lounge Added Successfully",
		description: `This event is scheduled for Hi`,
		icon: "i-lucide-calendar-days",
		color: "success",
	});
}

const clearAllInputs = () => {
	formRef.value?.clear();
	NewLoungeFormData.value = createEmptyLoungeForm();
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};

const deleteLounge = async (ObjectID: any = 1) => {
	const overlay = useOverlay()
		.create(LazyAdminConfirmationModal)
		.open({ id: ObjectID, model: "Lounge" });

	const result = await overlay.result;
	if (result) {
		navigateTo("/admin/lounges/");
		toast.add({
			title: "Lounge Deleted successfully",
			icon: "material-symbols:check-circle",
			color: "success",
		});
	}
};

const {
	data: airports,
	status: airportFetchStatus,
	refresh: airportFunctionRefresh,
} = await useLazyFetch<{ id: number; name: string }[]>(
	"/api/countries.json",
	{ immediate: false },
);

const {
	data: countries,
	status: countriesFetchStatus,
	refresh: countryFunctionRefresh,
} = await useLazyFetch<
	{ id: number; name: string; code: string }[]
>("/api/airports.json", { immediate: false });

const {
	data: terminals,
	status: terminalFetchStatus,
	refresh: terminalFunctionRefresh,
} = await useLazyFetch<
	{
		id: number;
		name: string;
		code: string;
		emoji: string;
	}[]
>("/api/countries.json", { immediate: false });

const {
	data: amenities,
	status: amenityFetchStatus,
	refresh: amenityFunctionRefresh,
} = await useLazyFetch<{ id: number; name: string }[]>(
	"/api/countries.json",
	{ immediate: false },
);

watch(
	() => NewLoungeFormData.value.amenities,
	(amenity) => {
		amenity?.forEach((i) => console.log(i));
	},
);

const removeAmenity = (id: number) => {
	NewLoungeFormData.value.amenities =
		NewLoungeFormData.value.amenities?.filter(
			(a) => a.id !== id,
		);
};

function onOpen() {
	if (!countries.value?.length) {
		countryFunctionRefresh();
	}

	if (!airports.value?.length) {
		airportFunctionRefresh();
	}
	if (!terminals.value?.length) {
		terminalFunctionRefresh();
	}

	if (!amenities.value?.length) {
		amenityFunctionRefresh();
	}
}

const emit = defineEmits<{ close: [boolean] }>();
</script>

<style scoped></style>
