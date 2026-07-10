<template>
	<div
		class="container bg-gray-100/40 relative mx-auto px-4 sm:px-6 lg:px-8">
		<div class="min-h-screen">
			<div class="mx-auto w-full p-8">
				<div>
					<h2
						class="text-center text-4xl font-semibold mb-6">
						Edit Public Profile -
						{{ profileState.first_name }}
						{{ profileState.middle_name ?? "" }}
						{{ profileState.last_name ?? "" }}
					</h2>
					<UBadge
						:label="store.user.role.role!"
						as="h2"
						class="text-lg block rounded-full w-fit mx-auto mb-4"
						color="info" />
					<UForm
						@submit="handleProfileEdit"
						:schema="ProfileEditSchema"
						:state="profileState"
						ref="profileEditForm"
						class="space-y-6">
						<div
							class="relative flex flex-col justify-center items-center gap-x-6 pb-6 border-b border-gray-200 dark:border-gray-800">
							<div class="flex flex-col mt-2 items-center">
								<UFormField name="profilePicture">
									<UFileUpload
										v-model="
											profileState.actual_profile_picture
										"
										accept="image/*"
										v-slot="{ open, removeFile }">
										<div
											class="flex flex-col items-center gap-3">
											<UAvatar
												:src="profilePicture"
												icon="i-lucide-image"
												:ui="{
													image: 'size-40',
													root: 'size-40',
													icon: 'size-10',
												}" />

											<div
												class="flex flex-col items-center gap-2">
												<UButton
													:label="
														profilePicture
															? 'Change image'
															: 'Upload image'
													"
													variant="outline"
													color="info"
													@click="open()" />

												<UButton
													v-if="profilePicture"
													label="Delete"
													color="error"
													variant="soft"
													class="cursor-pointer"
													@click="removeFile()" />

												<UButton
													v-if="
														store.user.profile
															.profile_picture
													"
													label="Remove"
													color="error"
													variant="ghost"
													@click="removeProfilePicture" />
											</div>
											<p class="text-xs text-muted">
												JPG, GIF or PNG. Max 2MB.
											</p>
										</div>
									</UFileUpload>
								</UFormField>
							</div>
						</div>

						<div
							class="border-b border-gray-200 dark:border-gray-800 pb-10">
							<label class="block text-sm font-medium mb-2"
								>Email address</label
							>
							<UInput
								v-model="store.user.email"
								type="email"
								disabled
								class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
						</div>
						<div
							class="grid grid-cols-1 gap-x-6 gap-y-6 sm:grid-cols-6">
							<div class="sm:col-span-3">
								<UFormField
									label="First Name"
									name="first_name"
									class="block text-sm font-medium mb-2">
									<input
										v-model="profileState.first_name"
										type="text"
										class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
								</UFormField>
							</div>
							<div class="sm:col-span-3">
								<UFormField
									label="Middle Name"
									name="middle_name"
									class="block text-sm font-medium mb-2">
									<input
										v-model="profileState.middle_name"
										type="text"
										class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
								</UFormField>
							</div>

							<div class="sm:col-span-3">
								<UFormField
									label="Last Name"
									name="last_name"
									class="block text-sm font-medium mb-2">
									<input
										v-model="profileState.last_name"
										type="text"
										class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
								</UFormField>
							</div>

							<div class="sm:col-span-6">
								<label
									class="block text-sm font-medium mb-2"
									>Bio</label
								>
								<textarea
									v-model="profileState.about"
									rows="4"
									class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
									placeholder="Tell us a bit about yourself..."></textarea>
							</div>
						</div>

						<div
							class="flex items-center justify-end gap-x-4 pt-6 border-t border-gray-200 dark:border-gray-800">
							<UButton
								color="neutral"
								variant="subtle"
								type="button"
								@click="profileEditFormRef?.clear()"
								class="text-sm font-semibold leading-6 text-gray-600 dark:text-gray-400 hover:text-gray-900 cursor-pointer">
								Cancel
							</UButton>
							<UButton
								type="submit"
								class="rounded-lg bg-blue-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-blue-500 focus-visible:outline focus-visible:outline-offset-2 focus-visible:outline-blue-600 cursor-pointer">
								Save Changes
							</UButton>
						</div>
					</UForm>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
import * as z from "zod";
const { $apiFetch } = useNuxtApp();
import type { FormSubmitEvent } from "@nuxt/ui";
import ProfileEditModalClient from "./ProfileEditModal.client.vue";
const toast = useToast();
const ProfileEditSchema = z.object({
	first_name: z.string().trim().min(2).max(255),
	middle_name: z
		.string()
		.trim()
		.max(255)
		.optional()
		.or(z.literal("")),
	last_name: z.string().trim().min(2).max(255),
	about: z.string().optional().or(z.literal("")),
	actual_profile_picture: z.file().nullable().optional(),
});
type ProfileEditSchema = z.output<typeof ProfileEditSchema>;

const store = useLoungeGetAppStore();
const selectedFile = ref<File | null>(null);
const previewUrl = ref<string | undefined>();

const profileState = ref<ProfileEditSchema>({
	first_name: "",
	middle_name: "",
	last_name: "",
	about: "",
	actual_profile_picture: undefined,
});

const modal = useOverlay().create(ProfileEditModalClient);

const profilePicture = computed(() => {
	if (profileState.value.actual_profile_picture) {
		return URL.createObjectURL(
			profileState.value.actual_profile_picture,
		);
	}

	return (
		store.user.profile.profile_picture ??
		(useColorMode().value === "dark"
			? "/default-user-profile-dark.png"
			: "/default-user-profile.png")
	);
});

watch(
	selectedFile,
	(file) => {
		if (previewUrl.value?.startsWith("blob:")) {
			URL.revokeObjectURL(previewUrl.value);
		}

		previewUrl.value = file
			? URL.createObjectURL(file)
			: undefined;

		profileState.value.actual_profile_picture = file;
	},
	{ immediate: true },
);

const removeProfilePicture = () => {
	if (previewUrl.value?.startsWith("blob:")) {
		URL.revokeObjectURL(previewUrl.value);
	}

	selectedFile.value = null;
	previewUrl.value = undefined;

	store.user.profile.profile_picture = null;
	profileState.value.actual_profile_picture = null;
};

onMounted(async () => {
	profileState.value = {
		first_name: store.user.profile.first_name ?? "",
		middle_name: store.user.profile.middle_name ?? "",
		last_name: store.user.profile.last_name ?? "",
		about: store.user.profile.about ?? "",
		actual_profile_picture: null,
	};
});

const profileEditFormRef = useTemplateRef(
	"profileEditForm",
);

const handleProfileEdit = async (
	event: FormSubmitEvent<ProfileEditSchema>,
) => {
	const formData = new FormData();

	formData.append(
		"first_name",
		profileState.value.first_name,
	);

	if (profileState.value.middle_name?.trim()) {
		formData.append(
			"middle_name",
			profileState.value.middle_name,
		);
	}
	formData.append(
		"last_name",
		profileState.value.last_name,
	);
	formData.append("role", "USER");

	if (profileState.value.about?.trim()) {
		formData.append("about", profileState.value.about);
	}

	if (profileState.value.actual_profile_picture) {
		formData.append(
			"actual_profile_picture",
			profileState.value.actual_profile_picture,
		);
	}
	modal.open();
	try {
		const data = await $apiFetch(
			`/accounts/profile/${store.user.profile.profile_id}/edit/`,
			{ method: "PATCH", body: formData },
		);

		console.log(data);
		modal.close();
		store.persistToStorageandHydrateStore(data);
		toast.add({
			title: `Success!`,
			description: `Profile updated successfully`,
			color: "success",
			duration: 5000,
		});
	} catch (error: any) {
		modal.close();
		toast.add({
			title: `Update Failed!`,
			description: `${error?.data?.message || "Unknown error"}`,
			color: "error",
			duration: 5000,
		});
	}
};
</script>

<style scoped></style>
