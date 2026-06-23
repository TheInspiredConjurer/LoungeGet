<template>
	<div
		class="container bg-gray-100/40 relative mx-auto px-4 sm:px-6 lg:px-8">
		<div class="min-h-screen">
			<div class="mx-auto w-full p-8">
				<div>
					<h2
						class="text-center text-4xl font-semibold mb-6">
						Edit Public Profile
					</h2>
					<UBadge
						:label="profileData.role"
						as="h2"
						class="text-lg block rounded-full w-fit mx-auto mb-4"
						color="info" />
					<form
						@submit.prevent="handleProfileEdit"
						class="space-y-6">
						<div
							class="relative flex flex-col justify-center items-center gap-x-6 pb-6 border-b border-gray-200 dark:border-gray-800">
							<div
								class="text-center mt-2"
								:class="
									store.user.profile.profile_picture
										? 'flex justify-center items-center gap-2'
										: ''
								">
								<div class="flex flex-col items-center">
									<UFileUpload
										v-model="selectedFile"
										accept="image/*"
										v-slot="{ open, removeFile }">
										<div
											class="flex flex-col items-center gap-3">
											<UAvatar
												:src="previewUrl"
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
														previewUrl
															? 'Change image'
															: 'Upload image'
													"
													variant="outline"
													color="info"
													@click="open()" />

												<UButton
													v-if="selectedFile"
													label="Cancel"
													color="neutral"
													variant="soft"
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
								</div>

								<!-- <div
									v-if="store.user.profile.profile_picture"
									class="flex flex-col items-center">
									<UButton
										label="Remove Picture"
										color="error"
										@click="removeProfilePicture" />

									<p
										class="mt-2 text-xs leading-5 text-gray-400">
										Remove Profile Picture
									</p>
								</div> -->
							</div>
						</div>

						<div
							class="border-b border-gray-200 dark:border-gray-800 pb-10">
							<label class="block text-sm font-medium mb-2"
								>Email address</label
							>
							<UInput
								v-model="profileData.email"
								type="email"
								disabled
								class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
						</div>
						<div
							class="grid grid-cols-1 gap-x-6 gap-y-6 sm:grid-cols-6">
							<div class="sm:col-span-3">
								<label
									class="block text-sm font-medium mb-2"
									>First name</label
								>
								<input
									v-model="profileData.firstName"
									type="text"
									class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
							</div>
							<div class="sm:col-span-3">
								<label
									class="block text-sm font-medium mb-2"
									>Middle name</label
								>
								<input
									v-model="profileData.middleName"
									type="text"
									class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
							</div>

							<div class="sm:col-span-3">
								<label
									class="block text-sm font-medium mb-2"
									>Last name</label
								>
								<input
									v-model="profileData.lastName"
									type="text"
									class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500" />
							</div>

							<div class="sm:col-span-6">
								<label
									class="block text-sm font-medium mb-2"
									>Bio</label
								>
								<textarea
									v-model="profileData.bio"
									rows="4"
									class="w-full rounded-lg border border-gray-300 dark:border-gray-700 bg-transparent px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
									placeholder="Tell us a bit about yourself..."></textarea>
							</div>
						</div>

						<div
							class="flex items-center justify-end gap-x-4 pt-6 border-t border-gray-200 dark:border-gray-800">
							<button
								type="button"
								class="text-sm font-semibold leading-6 text-gray-600 dark:text-gray-400 hover:text-gray-900">
								Cancel
							</button>
							<button
								type="submit"
								class="rounded-lg bg-blue-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-blue-500 focus-visible:outline focus-visible:outline-offset-2 focus-visible:outline-blue-600">
								Save Changes
							</button>
						</div>
					</form>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const store = useLoungeGetAppStore();
const selectedFile = ref<File | null>(null);
const previewUrl = ref<string | undefined>();
const profileData = ref({
	firstName: "Jane",
	middleName: "",
	lastName: "Doe",
	email: "jane.doe@example.com",
	bio: "",
	user_profile_picture: "",
	role: "USER",
});

const handleProfileEdit = () => {
	console.log("Saving profile data:", profileData.value);
};

const profilePicture = computed(() => {
	const user_profile_picture =
		store.user.profile.profile_picture;

	if (
		user_profile_picture &&
		user_profile_picture !== "null" &&
		user_profile_picture !== "undefined"
	) {
		return user_profile_picture;
	}

	return useColorMode().value === "dark"
		? "/default-user-profile-dark.png"
		: "/default-user-profile.png";
});

const fileInput = useTemplateRef("profilePictureInput");

watch(
	selectedFile,
	(file) => {
		if (previewUrl.value?.startsWith("blob:")) {
			URL.revokeObjectURL(previewUrl.value);
		}

		if (file) {
			previewUrl.value = URL.createObjectURL(file);
		} else {
			previewUrl.value =
				store.user.profile.profile_picture ?? undefined;
		}
	},
	{ immediate: true },
);

const removeProfilePicture = () => {
	if (previewUrl.value?.startsWith("blob:")) {
		URL.revokeObjectURL(previewUrl.value);
	}

	selectedFile.value = null;
	store.user.profile.profile_picture = null;
};
</script>

<style scoped></style>
