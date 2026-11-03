<template>
	<div class="container bg-gray-100/40 relative mx-auto px-4 sm:px-6 lg:px-8">
		<div class="min-h-screen">
			<div class="mx-auto w-full p-8">
				<div>
					<h2 class="text-center text-4xl font-semibold mb-6">
						Edit Public Profile -
						{{store.user.profile.first_name}}
						{{store.user.profile.middle_name??null}}
						{{store.user.profile.last_name??null}}
					</h2>
					<UBadge :label="store.user.role.name!" as="h2" class="text-lg block rounded-full w-fit mx-auto mb-4"
						color="info" />
					<UForm @submit="handleProfileEdit" :schema="ProfileEditSchema" :state="profileState" ref="profileEditForm"
						class="space-y-6">
						<div
							class="relative flex flex-col justify-center items-center gap-x-6 pb-6 border-b border-gray-200 dark:border-gray-800">
							<div class="flex flex-col mt-2 items-center">
								<UFormField name="profilePicture">
									<UFileUpload v-model="profileState.profile_picture" accept="image/*" v-slot="{open}">
										<div class="flex flex-col items-center gap-3">
											<UAvatar :src="profilePicture" icon="i-lucide-image" :ui="{
												image: 'size-40',
												root: 'size-40',
												icon: 'size-10',
											}" />

											<div class="flex flex-col items-center gap-2">
												<UButton :label="hasCustomProfilePicture? 'Change image':'Upload image'" variant="outline"
													color="info" @click="open()" />

												<UButton v-if="hasCustomProfilePicture" label="Delete" color="error" variant="soft"
													class="cursor-pointer" @click="removeProfilePicture" />
											</div>
											<p class="text-xs text-muted">
												JPG, GIF or PNG. Max 2MB.
											</p>
										</div>
									</UFileUpload>
								</UFormField>
							</div>
						</div>

						<div class="border-b border-gray-200 dark:border-gray-800 pb-10">
							<label class="block text-sm font-medium mb-2">Email address</label>
							<UInput v-model="store.user.email" type="email" disabled
								class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
						</div>
						<div class="grid grid-cols-1 gap-x-6 gap-y-6 sm:grid-cols-6">
							<div class="sm:col-span-3">
								<UFormField label="First Name" name="first_name" class="block text-sm font-medium mb-2">
									<input v-model="profileState.first_name" type="text"
										class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
								</UFormField>
							</div>
							<div class="sm:col-span-3">
								<UFormField label="Middle Name" name="middle_name" class="block text-sm font-medium mb-2">
									<input v-model="profileState.middle_name" type="text"
										class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
								</UFormField>
							</div>

							<div class="sm:col-span-3">
								<UFormField label="Last Name" name="last_name" class="block text-sm font-medium mb-2">
									<input v-model="profileState.last_name" type="text"
										class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
								</UFormField>
							</div>

							<div class="sm:col-span-6">
								<label class="block text-sm font-medium mb-2">Bio</label>
								<textarea v-model="profileState.about" rows="4"
									class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
									placeholder="Tell us a bit about yourself..."></textarea>
							</div>
						</div>

						<div class="flex items-center justify-end gap-x-4 pt-6 border-t border-gray-200 dark:border-gray-800">
							<UButton color="error" variant="solid" type="button" :ui="{base: 'dark:bg-red-700'}"
								@click="handleProfileDelete" class="text-sm font-semibold leading-6 text-white  cursor-pointer">
								Delete Profile
							</UButton>
							<UButton color="neutral" variant="subtle" type="button" @click="profileEditFormRef?.clear()"
								class="text-sm font-semibold leading-6 text-gray-600 dark:text-gray-200 hover:text-gray-900 cursor-pointer">
								Cancel
							</UButton>
							<UButton type="submit"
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
import type {FormSubmitEvent, FileUploadItem} from "@nuxt/ui";
import {ModalsProfileEditModal, ModalsUserConfirmationModal} from "#components";

const toast=useToast();
const ProfileEditSchema=z.object({
	first_name: z.string().trim().min(2).max(255),
	middle_name: z.string().trim().max(255).optional(),
	last_name: z.string().trim().min(2).max(255),
	about: z.string().optional(),
	profile_picture: z.file().nullable().optional(),
});
type ProfileEditSchema=z.output<typeof ProfileEditSchema>;

const store=useLoungeGetAppStore();
const previewUrl=ref<string|null>();
const isDeleted=ref<boolean>(false);

const profileState=ref<ProfileEditSchema>({
	first_name: "",
	middle_name: "",
	last_name: "",
	about: "",
	profile_picture: null as File|null,
});

const profileEditModal=useOverlay().create(ModalsProfileEditModal);
const deleteProfileConfirmationModal=useOverlay().create(ModalsUserConfirmationModal);

const hasCustomProfilePicture=computed(() => {
	if (previewUrl.value) {
		return true;
	}

	if (isDeleted.value) {
		return false;
	}

	return Boolean(store.user.profile.profile_picture);
});
const profilePicture=computed(() => {
	if (previewUrl.value) return previewUrl.value;
	if (isDeleted.value)
		return useColorMode().value==="dark"
			? "/default-user-profile-dark.png"
			:"/default-user-profile.png";

	const dbPicture=store.user.profile.profile_picture;

	if (dbPicture) {
		// If the DB string already starts with http:// or https://, just return it directly!
		if (
			dbPicture.startsWith("http://")||
			dbPicture.startsWith("https://")
		) {
			return dbPicture;
		}
		// Otherwise, prepend your media base safely
		return `${useRuntimeConfig().public.mediaBase}${dbPicture}`;
	}

	return useColorMode().value==="dark"
		? "/default-user-profile-dark.png"
		:"/default-user-profile.png";
});

const populateForm=() => {
	profileState.value={
		first_name: store.user.profile.first_name??"",
		middle_name: store.user.profile.middle_name??"",
		last_name: store.user.profile.last_name??"",
		about: store.user.profile.about??"",
	};
};

watch(
	() => profileState.value.profile_picture,
	(file) => {
		if (previewUrl.value?.startsWith("blob:")) {
			URL.revokeObjectURL(previewUrl.value);
		}

		previewUrl.value=null;

		if (file) {
			// Selecting a new picture cancels any pending deletion.
			isDeleted.value=false;

			previewUrl.value=URL.createObjectURL(file);
		}
	},
);

const removeProfilePicture=() => {
	// Clear the currently selected file.
	profileState.value.profile_picture=null;

	if (previewUrl.value?.startsWith("blob:")) {
		URL.revokeObjectURL(previewUrl.value);
	}

	previewUrl.value=null;

	// Request deletion only if a stored picture actually exists.
	isDeleted.value=Boolean(
		store.user.profile.profile_picture,
	);
};

const profileEditFormRef=useTemplateRef(
	"profileEditForm",
);

const handleProfileEdit=async (
	event: FormSubmitEvent<ProfileEditSchema>,
) => {
	const formData=new FormData();

	// Required profile fields
	formData.append(
		"first_name",
		profileState.value.first_name.trim(),
	);

	formData.append(
		"last_name",
		profileState.value.last_name.trim(),
	);

	// Send empty strings when users want to clear these fields.
	// This assumes the DRF serializer accepts blank values.
	formData.append(
		"middle_name",
		profileState.value.middle_name?.trim()??"",
	);

	formData.append(
		"about",
		profileState.value.about?.trim()??"",
	);

	// Profile picture: three distinct states.
	if (profileState.value.profile_picture) {
		// State 1: Upload a new picture.
		formData.append(
			"profile_picture",
			profileState.value.profile_picture,
		);
	} else if (isDeleted.value) {
		// State 2: Explicitly delete the existing picture.
		formData.append(
			"remove_profile_picture",
			"true",
		);
	}

	// State 3: Neither field is sent.
	// The existing picture must remain unchanged.

	profileEditModal.open();
	try {
		const response: any=await useClientSideFetch(
			`/accounts/profile/${store.user.profile.profile_id}/edit/`,
			{
				method: "PATCH",
				body: formData,
				timeout: 15000
			},
		);

		// Adjust this according to the actual API response.
		const updatedProfile=response.data;

		store.$patch((state) => {
			state.user.profile.profile_picture=
				updatedProfile.profile_picture;

			state.user.profile.first_name=
				updatedProfile.first_name;

			state.user.profile.middle_name=
				updatedProfile.middle_name;

			state.user.profile.last_name=
				updatedProfile.last_name;

			state.user.profile.about=
				updatedProfile.about;
		});

		// Reset temporary state only after success.
		isDeleted.value=false;
		profileState.value.profile_picture=null;

		if (previewUrl.value?.startsWith("blob:")) {
			URL.revokeObjectURL(previewUrl.value);
		}

		previewUrl.value=null;

		profileEditModal.close();

		toast.add({
			title: "Success!",
			description: "Profile updated successfully",
			color: "success",
			duration: 5000,
		});
	} catch (error: any) {
		profileEditModal.close();
		profileState.value.profile_picture=null;
		if (previewUrl.value?.startsWith("blob:")) {
			URL.revokeObjectURL(previewUrl.value);
		}

		previewUrl.value=null;
		isDeleted.value=false;
		console.log(error);
		toast.add({
			title: "Update Failed!",
			description:
				`${error?.data?.message??"Unknown error"}
				Your changes have been reversed`,
			color: "error",
			duration: 5000,
		});
		populateForm();
	}
};


const handleProfileDelete=async (
	event: Event,
) => {
	await deleteProfileConfirmationModal.open({title: "Delete Profile?", description: "Are you sure you want to delete your profile and all associated data? THIS ACTION CANNOT BE UNDONE", acceptButtonMessage: "Delete Profile", acceptButtonColor: "error"});

};


onMounted(async () => {
	populateForm();
});

onBeforeUnmount(() => {
	if (previewUrl.value?.startsWith("blob:")) {
		URL.revokeObjectURL(previewUrl.value);
	}
});

</script>

<style scoped></style>
