<template>
	<section id="blog_add_or_edit">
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
								? "Blog Name here"
								: "Add Blog"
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
						@click="deleteBlog(2)"
						v-if="route.meta.edit" />
				</div>
			</template>

			<template #default>
				<UForm
					:schema="NewBlogAddSchema"
					:state="NewBlogFormData"
					@submit="handleAddNewBlog"
					ref="formRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField
						label="Blog Title"
						name="name"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewBlogFormData.title"
							placeholder="Enter blog title"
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
							v-model="NewBlogFormData.slug"
							placeholder="slug will appear here"
							disabled
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Status"
						name="status"
						:ui="{
							root: 'col-span-12 lg:col-span-1 lg:pt-6',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelect
							:items="BlogStatusCriteria"
							v-model="defaultBlogStatusCriteria"
							value-key="value"
							color="info"
							size="xl"
							class="w-full"
							placeholder="Select status" />
					</UFormField>

					<UFormField
						label="Tags"
						name="tags"
						:ui="{
							root: 'col-span-12 lg:col-span-1 pt-0 lg:pt-6',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelectMenu
							:items="tags"
							:loading="blogTagsFetchStatus === 'pending'"
							v-model="NewBlogFormData.tags"
							multiple
							:search-input="false"
							label-key="name"
							color="info"
							size="xl"
							class="w-full"
							placeholder="Select tags"
							@update:open="onOpen" />

						<div class="mt-2 flex flex-wrap gap-2">
							<UButton
								v-for="tag in NewBlogFormData.tags"
								:key="tag.id"
								class="font-bold rounded-full dark:text-white"
								size="md"
								color="info"
								trailing-icon="material-symbols:close"
								@click="removeBlogTag(tag.id)">
								{{ tag.name }}
							</UButton>
						</div>
					</UFormField>

					<UFormField
						label="Blog Content"
						name="content"
						:ui="{
							root: 'col-span-12 lg:col-span-2',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<ClientOnly fallback="Loading Editor...">
							<EditorBlogEditor
								v-model="NewBlogFormData.content" />
						</ClientOnly>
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
import { ModalsAdminConfirmationModal } from "#components";
import * as z from "zod";

definePageMeta({
	layout: "admin-facing",
});
useSeoMeta({ title: "Add New Blog" });

const route = useRoute();
if (route.meta.edit) {
	const id = computed(() => useRoute().params.id);

	const {
		data: blog,
		status,
		refresh,
	} = await useLazyFetch<
		{ name: string; code: string; emoji: string }[]
	>("/api/countries.json", { immediate: false });

	useSeoMeta({
		title: () => `Editing (Insert Blog name here)`,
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

const NewBlogAddSchema = z.object({
	title: z
		.string()
		.trim()
		.min(2, "Amenity Name must be at least 2 characters"),

	slug: z
		.string()
		.min(1)
		.regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/, {
			message: "Invalid slug format",
		}),

	status: z.enum([
		"DRAFT",
		"PUBLISHED",
		"PENDING_REVIEW",
		"REJECTED",
	]),

	tags: z
		.array(
			z.object({ id: z.number(), name: z.string().min(1) }),
		)
		.default([]),
	content: z
		.record(z.string(), z.any())
		.refine(
			(val) => val.type === "doc",
			"Invalid editor content",
		),
});

type NewBlogFormInput = z.input<typeof NewBlogAddSchema>;
type NewBlogFormOutput = z.output<typeof NewBlogAddSchema>;

const createEmptyBlogForm = (): NewBlogFormInput => ({
	title: "",
	slug: "",
	status: "DRAFT",
	tags: [],
	content: { type: "doc", content: [] },
});

const BlogStatusCriteria = ref([
	{ label: "DRAFT", value: "DRAFT" },
	{ label: "PUBLISHED", value: "PUBLISHED" },
	{ label: "PENDING_REVIEW", value: "PENDING_REVIEW" },
	{ label: "REJECTED", value: "REJECTED" },
] satisfies SelectItem[]);

const defaultBlogStatusCriteria = ref<
	"ACTIVE" | "DRAFT" | "INACTIVE"
>("INACTIVE");

const NewBlogFormData: Ref<NewBlogFormInput> = ref(
	createEmptyBlogForm(),
);

async function handleAddNewBlog(
	event: FormSubmitEvent<NewBlogFormOutput>,
) {
	console.log(event.data);
	toast.add({
		title: "Blog Added Successfully",
		description: `This event is scheduled for Hi`,
		icon: "i-lucide-calendar-days",
		color: "success",
	});
}

const clearAllInputs = () => {
	formRef.value?.clear();
	NewBlogFormData.value = createEmptyBlogForm();
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};

const deleteBlog = async (ObjectID: any = 1) => {
	const overlay = useOverlay()
		.create(ModalsAdminConfirmationModal)
		.open({ id: ObjectID, model: "Blog" });

	const result = await overlay.result;
	if (result) {
		navigateTo("/admin/blogs/");
		toast.add({
			title: "Blog Deleted successfully",
			icon: "material-symbols:check-circle",
			color: "success",
		});
	}
};

const {
	data: tags,
	status: blogTagsFetchStatus,
	refresh: blogTagsFunctionRefresh,
} = await useLazyFetch<{ id: number; name: string }[]>(
	"/api/countries.json",
	{ immediate: false },
);

watch(
	() => NewBlogFormData.value.tags,
	(tag) => {
		tag?.forEach((i) => console.log(i));
	},
);

const removeBlogTag = (id: number) => {
	NewBlogFormData.value.tags =
		NewBlogFormData.value.tags?.filter((a) => a.id !== id);
};

function onOpen() {
	if (!tags.value?.length) {
		blogTagsFunctionRefresh();
	}
}

const emit = defineEmits<{ close: [boolean] }>();
</script>

<style scoped></style>
