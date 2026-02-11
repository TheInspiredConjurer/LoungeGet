<template>
	<section id="airport_add_or_edit">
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
								? "Airport Name here"
								: "Add Airport"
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
						@click="deleteAirport(2)"
						v-if="route.meta.edit" />
				</div>
			</template>

			<template #default>
				<UForm
					:schema="NewAirportAddSchema"
					:state="NewAirportFormData"
					@submit="handleAddNewAirport"
					ref="formRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField
						label="Airport Name"
						name="AirportName"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.AirportName"
							placeholder="Enter airport name"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="ICAO Code"
						name="icao"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.icao"
							placeholder="Enter ICAO code (e.g. EGLL)"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="IATA Code (optional)"
						name="iata"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.iata"
							placeholder="Enter IATA code (e.g. LHR)"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="City"
						name="city"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.city"
							placeholder="Enter airport city"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Subd"
						name="subd"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.subd"
							placeholder="Enter Subd name"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Country"
						name="country"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelectMenu
							size="xl"
							color="info"
							:items="countries"
							:loading="status === 'pending'"
							label-key="name"
							:search-input="{ icon: 'i-lucide-search' }"
							placeholder="Select country"
							class="w-full"
							@update:open="onOpen"
							:ui="{
								trailingIcon:
									'group-data-[state=open]:rotate-180 transition-transform duration-200',
							}">
							<template #leading="{ modelValue, ui }">
								<span
									v-if="modelValue"
									class="size-5 text-center">
									{{ modelValue?.emoji }}
								</span>
								<UIcon
									v-else
									name="i-lucide-earth"
									:class="ui.leadingIcon()" />
							</template>
							<template #item-leading="{ item }">
								<span class="size-5 text-center">
									{{ item.emoji }}
								</span>
							</template>
						</USelectMenu>
					</UFormField>

					<UFormField
						label="Latitude"
						name="latitude"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.latitude"
							placeholder="Enter latitude co-ordinates"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Longitude"
						name="longitude"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.longitude"
							placeholder="Enter longitude co-ordinates"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Time Zone"
						name="timeZone"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.timeZone"
							placeholder="Enter Time Zone (in IANA format)"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Location Identifier (LID)"
						name="LID"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAirportFormData.LID"
							placeholder="Enter US LID (Location Identifier code)"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Airport Images"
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
							label="Add Images Here"
							description="JPG or PNG files only; max 10MB"
							:dropzone="true"
							:interactive="true"
							v-model="NewAirportFormData.image"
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
import type { FormSubmitEvent } from "@nuxt/ui";
import { LazyAdminConfirmationModal } from "#components";
import * as z from "zod";

const route = useRoute();

if (route.meta.edit) {
	const id = computed(() => useRoute().params.id);

	const {
		data: countries,
		status,
		execute,
	} = await useLazyFetch<
		{ name: string; code: string; emoji: string }[]
	>("/api/countries.json", { immediate: false });

	useSeoMeta({
		title: () => `Editing (Insert Airport name here)`,
	});
}

definePageMeta({
	layout: "admin-facing",
	breadcrumb: [
		{ label: "Admin" },
		{ label: "Dashboard", to: "/admin/dashboard/" },
		{ label: "Airport" },
		{
			label: "Add Or Edit Airport",
			to: "/admin/airports/add-or-edit/",
		},
	],
});

useSeoMeta({ title: "Add New Airport" });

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

const NewAirportAddSchema = z.object({
	AirportName: z
		.string()
		.trim()
		.min(2, "Airport Name must be at least 2 characters"),

	icao: z
		.string()
		.trim()
		.length(4, "ICAO code must be exactly 4 characters")
		.transform((v) => v.toUpperCase()),

	iata: z
		.string()
		.trim()
		.transform((v) => (v === "" ? null : v))
		.pipe(
			z
				.string()
				.length(3, "IATA code must be exactly 3 characters")
				.nullable(),
		)
		.transform((v) =>
			typeof v === "string" ? v.toUpperCase() : v,
		),

	city: z
		.string()
		.trim()
		.min(2, "City name must be at least 2 characters"),

	subd: z
		.string()
		.trim()
		.min(2, "Subd name must be at least 2 characters"),

	country: z
		.string()
		.trim()
		.min(4, "Country name must be at least 4 characters"),

	latitude: z
		.string()
		.trim()
		.refine(
			(val) => {
				const num = Number(val);
				return (
					Number.isFinite(num) && num >= -90 && num <= 90
				);
			},
			{
				message:
					"Latitude must be a decimal between -90 and 90",
			},
		),

	longitude: z
		.string()
		.trim()
		.refine(
			(val) => {
				const num = Number(val);
				return (
					Number.isFinite(num) && num >= -180 && num <= 180
				);
			},
			{
				message:
					"Logitude must be a decimal between -180 and 180",
			},
		),

	timeZone: z
		.string()
		.trim()
		.refine((tz) => timezones.includes(tz), {
			message: "Invalid IANA timezone",
		}),

	LID: z
		.string()
		.trim()
		.toUpperCase()
		.regex(
			/^[A-Z0-9]{3,5}$/,
			"Invalid FAA Location Identifier (LID)",
		),
	image: z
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

type NewAirportFormInput = z.input<
	typeof NewAirportAddSchema
>;
type NewAirportFormOutput = z.output<
	typeof NewAirportAddSchema
>;

const createEmptyAirportForm = (): NewAirportFormInput => ({
	AirportName: "",
	icao: "",
	iata: "",
	city: "",
	subd: "",
	country: "",
	latitude: "",
	longitude: "",
	timeZone: "",
	LID: "",
	image: null as File[] | null,
});

const NewAirportFormData: Ref<NewAirportFormInput> = ref(
	createEmptyAirportForm(),
);

async function handleAddNewAirport(
	event: FormSubmitEvent<NewAirportFormOutput>,
) {
	console.log(event.data);
	toast.add({
		title: "Airport Added Successfully",
		description: `This event is scheduled for Hi`,
		icon: "i-lucide-calendar-days",
		color: "success",
	});
}

const clearAllInputs = () => {
	formRef.value?.clear();
	NewAirportFormData.value = createEmptyAirportForm();
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};

const deleteAirport = async (ObjectID: any = 1) => {
	const overlay = useOverlay()
		.create(LazyAdminConfirmationModal)
		.open({ id: ObjectID, model: "Airport" });

	const result = await overlay.result;
	if (result) {
		navigateTo("/admin/airports/");
		toast.add({
			title: "Airport Deleted successfully",
			icon: "material-symbols:check-circle",
			color: "success",
		});
	}
};

const {
	data: countries,
	status,
	execute,
} = await useLazyFetch<
	{ name: string; code: string; emoji: string }[]
>("/api/countries.json", { immediate: false });

function onOpen() {
	if (!countries.value?.length) {
		execute();
	}
}

const emit = defineEmits<{ close: [boolean] }>();
</script>

<style scoped></style>
