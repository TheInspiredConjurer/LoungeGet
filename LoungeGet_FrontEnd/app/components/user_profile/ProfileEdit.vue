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
							<input
								type="file"
								accept="*.jpg, *.png, *.gif, image/*"
								id="custom-file-input"
								class="opacity-0 absolute size-24 -top-2 -z-1"
								ref="profilePictureInput"
								@change="previewProfilePicture" />

							<NuxtImg
								:src="profilePicture"
								alt="Avatar preview"
								class="size-24 flex-none rounded-full object-cover bg-gray-100" />
							<div
								class="text-center mt-2"
								:class="[
									store.user.profile.profile_picture
										? 'flex justify-center items-center gap-2'
										: '',
								]">
								<div class="flex flex-col items-center">
									<label
										for="custom-file-input"
										class="rounded-md bg-white dark:bg-gray-800 px-3 py-2 text-sm font-semibold shadow-sm ring-1 ring-inset ring-gray-300 dark:ring-gray-700 hover:bg-gray-50 dark:hover:bg-gray-700">
										Change picture
									</label>
									<p
										class="mt-2 text-xs leading-5 text-gray-400">
										JPG, GIF or PNG. Max 2MB.
									</p>
								</div>
								<div
									v-if="store.user.profile.profile_picture"
									class="flex flex-col items-center">
									<UButton
										label="Remove Picture"
										color="error"
										@click="RemoveProfilePicture" />
									<p
										class="mt-2 text-xs leading-5 text-gray-400">
										Remove Profile Picture
									</p>
								</div>
							</div>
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

							<div class="sm:col-span-4">
								<label
									class="block text-sm font-medium mb-2"
									>Email address</label
								>
								<input
									v-model="profileData.email"
									type="email"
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
import ContentAndBlogPerformance from '../admin/ContentAndBlogPerformance.vue';

const store = useLoungeGetAppStore();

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

const previewProfilePicture = (e: Event) => {
	const file = fileInput.value!.files?.[0];
	if (file !== null) {
		store.user.profile.profile_picture =
			URL.createObjectURL(file as Blob);
	} else {
		return;
	}
};

const RemoveProfilePicture = (e: Event) => {
	const imageUrl = store.user.profile.profile_picture;
	if (imageUrl) {
		URL.revokeObjectURL(imageUrl);
		store.user.profile.profile_picture = null;
	} else {
		return;
	}
};
</script>

<style scoped></style>
