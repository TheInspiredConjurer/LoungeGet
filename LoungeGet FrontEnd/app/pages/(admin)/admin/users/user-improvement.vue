<template>
	<section id="user_role_management">
		<UCard :ui="{ root: 'min-h-full' }">
			<template #header>
				<div
					class="w-full flex flex-col gap-5 items-center">
					<h1
						class="text-center font-semibold text-gray-900 uppercase text-4xl sm:text-5xl lg:text-5xl">
						Manage User Role
					</h1>
					<h2
						class="text-center font-medium text-gray-700 text-sm sm:text-base lg:text-lg">
						Enter the user's email and choose the
						appropriate role.
					</h2>
				</div>
			</template>

			<template #default>
				<UForm
					:schema="getUserFromEmailSchema"
					:state="emailFormData"
					@submit="handleEmailCheck"
					ref="emailFormRef"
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
							v-model="emailFormData.email"
							placeholder="Enter user email"
							color="info"
							size="xl"
							class="w-full" />
					</UFormField>

					<div class="col-span-12 lg:col-span-2">
						<div
							class="w-full flex flex-col lg:flex-row gap-2 lg:justify-end">
							<UButton
								label="Check"
								color="info"
								variant="solid"
								size="xl"
								type="submit"
								class="justify-center" />
							<UButton
								label="Clear All"
								color="warning"
								variant="solid"
								size="xl"
								type="button"
								@click="clearAll"
								class="justify-center cursor-pointer" />
						</div>
					</div>
				</UForm>

				<section
					v-if="foundUser"
					class="mt-12 border-t pt-8 border-gray-200 dark:border-gray-800">
					<div
						class="w-full flex flex-col gap-3 items-center mb-6">
						<h3
							class="text-center font-semibold text-gray-900 uppercase text-2xl">
							User Found
						</h3>
						<NuxtLink
							:to="`/users/${foundUser.id}`"
							class="inline-flex text-info font-extrabold text-2xl items-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:bg-info/20 hover:bg-info/10 transition-all duration-200 ease-in-out">
							{{ foundUser.email }}
						</NuxtLink>
						<div
							class="flex gap-2 items-center justify-center mt-2">
							<span class="text-gray-700 font-medium"
								>Currently Assigned Role:</span
							>
							<span class="font-extrabold text-gray-900">{{
								currentRoleLabel
							}}</span>
						</div>
					</div>

					<UForm
						:schema="UserRoleChangeSchema"
						:state="roleFormData"
						@submit="handleUserRoleChange"
						ref="roleFormRef"
						class="my-4 flex flex-col gap-6">
						<UFormField
							name="role"
							label="Select New Role"
							:ui="{
								root: 'col-span-12 lg:col-span-1',
								labelWrapper:
									'justify-center lg:justify-center',
							}">
							<URadioGroup
								v-model="roleFormData.role"
								:items="items"
								orientation="horizontal"
								color="info"
								:ui="{
									root: 'mt-2',
									fieldset:
										'justify-center items-center gap-20',
									item: 'text-xl items-center',
								}" />
						</UFormField>

						<div class="col-span-12 lg:col-span-2">
							<div
								class="w-full flex flex-col lg:flex-row gap-2 lg:justify-end">
								<UButton
									label="Update Role"
									color="success"
									variant="solid"
									size="xl"
									type="submit"
									class="justify-center" />
								<UButton
									label="Cancel"
									color="neutral"
									variant="solid"
									size="xl"
									type="button"
									@click="closeResults"
									class="justify-center cursor-pointer" />
							</div>
						</div>
					</UForm>
				</section>
				<section
					v-else-if="foundUser == null"
					class="mt-12 border-t pt-8 border-gray-200 dark:border-gray-800">
					<div
						class="w-full flex flex-col gap-3 items-center mb-6">
						<h3
							class="text-center font-semibold text-gray-900 uppercase text-2xl">
							No User Found!
						</h3>
					</div>
				</section>
        <section v-else>
				</section>
			</template>
		</UCard>
	</section>
</template>
<script setup lang="ts">
import { ref, computed, type Ref } from "vue";
import * as z from "zod";
import type { FormSubmitEvent } from "@nuxt/ui";

definePageMeta({ layout: "admin-facing" });
useSeoMeta({ title: "User Role Management" });

type Role = { id: number; name: "ADMIN" | "USER" };

type User = { id: string; email: string; role: Role };

interface NuxtFormInstance {
	clear: (path?: string) => void;
	validate: <T>() => Promise<T>;
	setErrors: (
		errors: { path: string; message: string }[],
	) => void;
}

const ROLES: Role[] = [
	{ id: 1, name: "ADMIN" },
	{ id: 2, name: "USER" },
];

const getUserFromEmailSchema = z.object({
	email: z.email("Must be a valid email address"),
});

const UserRoleChangeSchema = z.object({
	role: z.number("Role is required"),
});

type GetUserFromEmailInput = z.infer<
	typeof getUserFromEmailSchema
>;
type UserRoleChangeInput = z.infer<
	typeof UserRoleChangeSchema
>;

const emailFormRef = ref<NuxtFormInstance | null>(null);
const roleFormRef = ref<NuxtFormInstance | null>(null);
const toast = useToast();

const items = computed(() =>
	ROLES.map((role) => ({
		label: role.name,
		value: role.id,
	})),
);

const SampleUserData: Ref<User[]> = ref([
	{
		id: "asdsds-1adia132-asaass",
		email: "ram@loungeget.com",
		role: { id: 1, name: "ADMIN" },
	},
]);

const emailFormData = ref<GetUserFromEmailInput>({
	email: "",
});

const foundUser = ref<User | null>(null);

const roleFormData = ref({
	role: foundUser.value?.role.id ?? 2,
});

const currentRoleLabel = computed(() => {
	return foundUser.value?.role.name ?? "Unknown";
});

async function handleEmailCheck(
	event: FormSubmitEvent<GetUserFromEmailInput>,
): Promise<void> {
	const targetEmail: string = event.data.email
		.trim()
		.toLowerCase();

	const userMatch: User | undefined =
		SampleUserData.value.find(
			(user) => user.email.toLowerCase() === targetEmail,
		);

	if (userMatch) {
		foundUser.value = userMatch;
		roleFormData.value.role = userMatch.role.id;

		toast.add({
			title: "User Located",
			description: `Account configuration loaded for ${userMatch.email}`,
			color: "success",
		});
	} else {
		foundUser.value = null;
		toast.add({
			title: "User Not Found",
			description: "No record matches that email address.",
			color: "error",
		});
	}
}
async function handleUserRoleChange(
	event: FormSubmitEvent<UserRoleChangeInput>,
): Promise<void> {
	if (!foundUser.value) return;

	try {
		const selectedRole = ROLES.find(
			(role) => role.id === event.data.role,
		);

		if (!selectedRole) {
			toast.add({
				title: "Invalid Role",
				description:
					"The selected role could not be resolved.",
				color: "error",
			});
			return;
		}

		foundUser.value.role = { ...selectedRole };

		const dbIndex = SampleUserData.value.findIndex(
			(user) => user.id === foundUser.value?.id,
		);

		if (dbIndex !== -1) {
			SampleUserData.value[dbIndex]!.role = {
				...selectedRole,
			};
		}

		toast.add({
			title: "Role Updated",
			description: `${foundUser.value.email} is now ${selectedRole.name}.`,
			color: "success",
		});

		console.log(event.data);
	} catch (error) {
		console.error(error);

		toast.add({
			title: "Update Failed",
			description:
				"An error occurred while updating the user role.",
			color: "error",
		});
	}
}
const closeResults = (): void => {
	foundUser.value = null;
	roleFormRef.value?.clear();
	roleFormData.value.role = undefined as any;
};

const clearAll = (): void => {
	emailFormRef.value?.clear();
	emailFormData.value.email = "";
	closeResults();

	toast.add({
		title: "All Fields Cleared",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};
</script>
