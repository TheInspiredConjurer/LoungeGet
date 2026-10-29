<template>
	<section id="amenity_add_or_edit">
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
								? "Amenity Name here"
								: "Add Amenity"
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
						@click="deleteAmenity(2)"
						v-if="route.meta.edit" />
				</div>
			</template>

			<template #default>
				<UForm
					:schema="NewAmenityAddSchema"
					:state="NewAmenityFormData"
					@submit="handleAddNewAmenity"
					ref="formRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField
						label="Amenity Name"
						name="name"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAmenityFormData.name"
							placeholder="Enter amenity name"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Slug"
						name="slug"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAmenityFormData.slug"
							placeholder="slug will appear here"
							disabled
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Icon"
						description="Any icon code from https://icones.js.org/"
						name="icon"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewAmenityFormData.icon"
							placeholder="icon code"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Premium?"
						name="status"
						:ui="{
							root: 'col-span-12 lg:col-span-1 mt-5',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelect
							:items="AmenityStatusCriteria"
							v-model="defaultAmenityStatusCriteria"
							value-key="value"
							color="info"
							size="xl"
							class="w-full"
							placeholder="Select status" />
					</UFormField>

					<UFormField
						label="Category"
						name="category"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelectMenu
							size="xl"
							color="info"
							:items="amenityCategories"
							:loading="
								amenityCategoryFetchStatus === 'pending'
							"
							label-key="name"
							:search-input="{ icon: 'i-lucide-search' }"
							placeholder="Select amenity category"
							class="w-full"
							@update:open="onOpen" />
					</UFormField>

					<!-- <UFormField
						label="Amenity Images"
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
							v-model="NewAmenityFormData.images"
							accept="image/*" />
					</UFormField> -->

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
import type { FormSubmitEvent, SelectItem } from "@nuxt/ui";
import { ModalsAdminConfirmationModal } from "#components";
import * as z from "zod";

definePageMeta({
	layout: "admin-facing",
});
useSeoMeta({title: "Add New Amenity"});



const route = useRoute();
if (route.meta.edit) {
	const id = computed(() => useRoute().params.id);

	const {
		data: amenity,
		status,
		refresh,
	} = await useLazyFetch<
		{ name: string; code: string; emoji: string }[]
	>("/api/countries.json", { immediate: false });

	useSeoMeta({
		title: () => `Editing (Insert Amenity name here)`,
	});
}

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



const NewAmenityAddSchema = z.object({
	name: z
		.string()
		.trim()
		.min(2, "Amenity Name must be at least 2 characters"),

	slug: z
		.string()
		.min(1)
		.regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/, {
			message: "Invalid slug format",
		}),

	icon: z
		.string()
		.min(1)
		.regex(/^i-[a-z0-9-:]+$/, {
			message: "Invalid icon format",
		}),

	isPremium: z.boolean(),
	category: z.enum(["category1", "category2", "category3"]),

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

type NewAmenityFormInput = z.input<
	typeof NewAmenityAddSchema
>;
type NewAmenityFormOutput = z.output<
	typeof NewAmenityAddSchema
>;

const AmenityStatusCriteria = ref([
	{ label: "Yes", value: true },
	{ label: "No", value: false },
] satisfies SelectItem[]);

const defaultAmenityStatusCriteria = ref<true | false>(
	false,
);

const createEmptyAmenityForm = (): NewAmenityFormInput => ({
	name: "",
	slug: "",
	icon: "",
	category: "category1",
	isPremium: false,
	// images: null as File[] | null,
});

const NewAmenityFormData: Ref<NewAmenityFormInput> = ref(
	createEmptyAmenityForm(),
);

async function handleAddNewAmenity(
	event: FormSubmitEvent<NewAmenityFormOutput>,
) {
	console.log(event.data);
	toast.add({
		title: "Amenity Added Successfully",
		description: `This event is scheduled for Hi`,
		icon: "i-lucide-calendar-days",
		color: "success",
	});
}

const clearAllInputs = () => {
	formRef.value?.clear();
	NewAmenityFormData.value = createEmptyAmenityForm();
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};

const deleteAmenity = async (ObjectID: any = 1) => {
	const overlay = useOverlay()
		.create(ModalsAdminConfirmationModal)
		.open({ id: ObjectID, model: "Amenity", name: "Some" });

	const result = await overlay.result;
	if (result) {
		navigateTo("/admin/amenities/");
		toast.add({
			title: "Amenity Deleted successfully",
			icon: "material-symbols:check-circle",
			color: "success",
		});
	}
};

const {
	data: amenities,
	status: amenityFetchStatus,
	refresh: amenityFunctionRefresh,
} = await useLazyFetch<{ id: number; name: string }[]>(
	"/api/countries.json",
	{ immediate: false },
);

const {
	data: amenityCategories,
	status: amenityCategoryFetchStatus,
	refresh: amenityCategoryFunctionRefresh,
} = await useLazyFetch<
	{
		id: number;
		name: string;
		code: string;
		emoji: string;
	}[]
>("/api/countries.json", { immediate: false });

watch(
	() => NewAmenityFormData.value.name,
	(newName) => {
		if (!newName) {
			NewAmenityFormData.value.slug = "";
			return;
		}

		NewAmenityFormData.value.slug =
			NewAmenityFormData.value.name
				.toLowerCase()
				.trim()
				.replace(/\s+/g, "-")
				.replace(/[^\w-]+/g, "")
				.replace(/--+/g, "-");
	},
);

function onOpen() {
	if (!amenities.value?.length) {
		amenityFunctionRefresh();
	}

	if (!amenityCategories.value?.length) {
		amenityCategoryFunctionRefresh();
	}
}
const emit = defineEmits<{ close: [boolean] }>();
</script>

<style scoped></style>
