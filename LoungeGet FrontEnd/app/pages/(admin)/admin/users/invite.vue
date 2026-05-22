<template>
	<section id="new_user_add">
		<UCard :ui="{ root: 'min-h-full' }">
			<template #header>
				<div
					class="w-full flex flex-col gap-5 items-center">
					<h1
						class="text-center font-semibold text-gray-900 uppercase text-4xl sm:text-5xl lg:text-5xl">
						Invite User
					</h1>
					<h2
						class="text-center font-medium text-gray-700 text-sm sm:text-base lg:text-lg">
						Enter the user's email and assign a role. They will receive an invitation to join LounGet.
					</h2>
				</div>
			</template>

			<template #default>
				<UForm
					:schema="NewUserInviteSchema"
					:state="NewUserInviteFormData"
					@submit="handleInviteNewUser"
					ref="formRef"
					class="my-4 flex flex-col gap-6">
					<UFormField
						label="Email"
						name="email"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<UInput
							v-model="NewUserInviteFormData.email"
							placeholder="Enter user email"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<UFormField
						label="Role"
						name="role"
						:ui="{
							root: 'col-span-12 lg:col-span-1',
							labelWrapper:
								'justify-center lg:justify-start',
						}">
						<USelect
							:items="UserRole"
							v-model="NewUserInviteFormData.role"
							value-key="value"
							color="info"
							size="xl"
							class="w-full"
							placeholder="Select status" />
					</UFormField>

					<div class="col-span-12 lg:col-span-2">
						<div
							class="w-full flex flex-col lg:flex-row gap-2 lg:justify-end">
							<UButton
								label="Invite"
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
import * as z from "zod";

definePageMeta({
	layout: "admin-facing",
});
useSeoMeta({ title: "Invite User" });

const route = useRoute();

const toast = useToast();
const formRef = ref();

const NewUserInviteSchema = z.object({
  email: z
    .string()
    .trim()
    .min(1, "Email is required")
    .email("Must be a valid email"),

  role: z.enum(["USER", "ADMIN"]),
});

type NewUserInviteFormInput = z.input<
	typeof NewUserInviteSchema
>;
type NewUserInviteFormOutput = z.output<
	typeof NewUserInviteSchema
>;

const createEmptyNewUserInviteForm =
	(): NewUserInviteFormInput => ({ email: "", role: "USER" as "USER" | "ADMIN", });

const UserRole = ref([
	{ label: "User", value: "USER" },
	{ label: "Admin", value: "ADMIN" },
] satisfies SelectItem[]);


const NewUserInviteFormData: Ref<NewUserInviteFormInput> =
	ref(createEmptyNewUserInviteForm());

async function handleInviteNewUser(
	event: FormSubmitEvent<NewUserInviteFormOutput>,
) {
	console.log(event.data);
	toast.add({
		title: "Invitation Sent",
		description: `The user has been sent an invitation to join LounGet`,
		icon: "material-symbols:check-circle",
		color: "success",
	});
}

const clearAllInputs = () => {
	formRef.value?.clear();
	NewUserInviteFormData.value =
		createEmptyNewUserInviteForm();
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};

const {
	data: users,
	status: userFetchStatus,
	refresh: userFunctionRefresh,
} = await useLazyFetch<
	{
		id: number;
		name: string;
		code: string;
		emoji: string;
	}[]
>("/api/countries.json", { immediate: false });

const emit = defineEmits<{ close: [boolean] }>();
</script>

<style scoped></style>
