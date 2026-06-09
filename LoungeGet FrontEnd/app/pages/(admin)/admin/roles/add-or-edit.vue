<template>
	<section id="role_add_or_edit">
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
								? "Role Name here"
								: "Add Role"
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
						@click="deleteRole(2)"
						v-if="route.meta.edit" />
				</div>
			</template>

			<template #default>
				<UForm
					:schema="NewRoleAddSchema"
					:state="NewRoleFormData"
					@submit="handleAddNewRole"
					ref="formRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField
						label="Role Name"
						name="name"
						:ui="{
							root: 'col-span-12',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewRoleFormData.role"
							placeholder="Enter role name"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<div class="col-span-12">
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

definePageMeta({
	layout: "admin-facing",
});
useSeoMeta({title: "Add New Role"});



const route = useRoute();
if (route.meta.edit) {
	const id = computed(() => useRoute().params.id);

	const {
		data: role,
		status,
		refresh,
	} = await useLazyFetch<
		{ name: string; code: string; emoji: string }[]
	>("/api/countries.json", { immediate: false });

	useSeoMeta({
		title: () => `Editing (Insert Role name here)`,
	});
}

const toast = useToast();
const formRef = ref();

const NewRoleAddSchema = z.object({
	role: z
		.string()
		.trim()
		.min(2, "Role Name must be at least 2 characters"),
	
});

type NewRoleFormInput = z.input<
	typeof NewRoleAddSchema
>;
type NewRoleFormOutput = z.output<
	typeof NewRoleAddSchema
>;

const createEmptyRoleForm = (): NewRoleFormInput => ({
	role: "",
});

const NewRoleFormData: Ref<NewRoleFormInput> = ref(
	createEmptyRoleForm(),
);

async function handleAddNewRole(
	event: FormSubmitEvent<NewRoleFormOutput>,
) {
	console.log(event.data);
	toast.add({
		title: "Role Added Successfully",
		description: `This event is scheduled for Hi`,
		icon: "i-lucide-calendar-days",
		color: "success",
	});
}

const clearAllInputs = () => {
	formRef.value?.clear();
	NewRoleFormData.value = createEmptyRoleForm();
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};

const deleteRole = async (ObjectID: any = 1) => {
	const overlay = useOverlay()
		.create(LazyAdminConfirmationModal)
		.open({ id: ObjectID, model: "Role" });

	const result = await overlay.result;
	if (result) {
		navigateTo("/admin/amenities/");
		toast.add({
			title: "Role Deleted successfully",
			icon: "material-symbols:check-circle",
			color: "success",
		});
	}
};

const {
	data: amenities,
	status: roleFetchStatus,
	refresh: roleFunctionRefresh,
} = await useLazyFetch<{ id: number; name: string }[]>(
	"/api/countries.json",
	{ immediate: false },
);

const {
	data: roleCategories,
	status: roleCategoryFetchStatus,
	refresh: roleCategoryFunctionRefresh,
} = await useLazyFetch<
	{
		id: number;
		name: string;
		code: string;
		emoji: string;
	}[]
>("/api/countries.json", { immediate: false });

watch(
	() => NewRoleFormData.value.role,
	(newRole) => {
		if (!newRole) {
			NewRoleFormData.value.role = "";
			return;
		}
	},
);

function onOpen() {
	if (!amenities.value?.length) {
		roleFunctionRefresh();
	}

	if (!roleCategories.value?.length) {
		roleCategoryFunctionRefresh();
	}
}
const emit = defineEmits<{ close: [boolean] }>();
</script>

<style scoped></style>
