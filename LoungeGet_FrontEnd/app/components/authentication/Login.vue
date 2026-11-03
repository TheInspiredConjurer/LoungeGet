<template>
	<div
		class="min-h-screen bg-linear-to-br from-background via-background to-muted/30 flex items-center justify-center p-6">
		<div
			class="pointer-events-none absolute inset-0 flex items-center justify-center opacity-[0.15] sm:opacity-[0.08] dark:opacity-[0.05]">
			<NuxtImg
				src="/onlyplane.png"
				alt="LoungeGet watermark"
				class="w-150 select-none"
				fit="contain" />
		</div>
		<div class="w-full max-w-md">
			<div class="flex justify-center mb-10">
				<NuxtLink to="/" class="flex items-center gap-2">
					<div class="bg-info/20 rounded-lg p-2">
						<NuxtImg
							src="/onlyplane.png"
							alt="LoungeGet logo"
							class="size-6" />
					</div>
					<span class="text-2xl font-bold text-foreground">
						LoungeGet
					</span>
				</NuxtLink>
			</div>

			<div
				class="relative bg-card/70 backdrop-blur-xl rounded-2xl p-8 sm:p-10 shadow-xl overflow-hidden">
				<div class="relative z-10">
					<UTabs
						:items="items"
						color="info"
						:orientation="deviceOrientation"
						:ui="{
							root: 'flex-col',
							trigger:
								'dark:data-[state=active]:text-white',
						}">
						<template #user-login>
							<div class="space-y-4 my-8">
								<h1
									class="text-center text-2xl sm:text-3xl font-bold text-foreground">
									Welcome Back
								</h1>
								<p
									class="text-justify sm:text-center text-muted-foreground">
									Access your lounges, reviews, and saved
									discoveries.
								</p>
							</div>

							<UForm
								@submit="UserLoginFormSubmit"
								:schema="UserLoginSchema"
								:state="userState"
								class="flex flex-col gap-8">
								<UFormField
									label="Email Address"
									name="email"
									:ui="{
										root: 'min-w-full',
										labelWrapper:
											'justify-center sm:justify-start',
									}">
									<UInput
										type="email"
										v-model="userState.email"
										size="xl"
										color="info"
										placeholder="Enter your email"
										class="w-full" />
								</UFormField>

								<UFormField
									label="Password"
									name="password"
									:ui="{
										root: 'min-w-full',
										labelWrapper:
											'justify-center sm:justify-start',
									}">
									<UInput
										placeholder="Enter password"
										:type="
											showPassword ? 'text' : 'password'
										"
										v-model="userState.password"
										size="xl"
										color="info"
										:ui="{
											root: 'w-full',
											trailing: 'pe-1',
										}">
										<template #trailing>
											<UButton
												color="info"
												variant="link"
												size="lg"
												:icon="
													showPassword
														? 'i-lucide-eye-off'
														: 'i-lucide-eye'
												"
												:aria-label="
													showPassword
														? 'Hide password'
														: 'Show password'
												"
												:aria-pressed="showPassword"
												aria-controls="password"
												@click="
													() => {
														showPassword = !showPassword;
													}
												"
												:ui="{
													base: 'group cursor-pointer focus-visible:bg-info/20 transition-all duration-200 ease-in-out hover:bg-info/20',
													leadingIcon:
														'dark:group-hover:text-white dark:group-focus:text-white transition-all duration-200 ease-in-out',
												}" />
										</template>
									</UInput>
								</UFormField>
								<UButton
									label="Log In"
									size="xl"
									color="info"
									type="submit"
									:disabled="LoginButtonDisabled"
									:ui="{
										base: 'cursor-pointer dark:text-gray-200 mt-4',
									}"
									block />
							</UForm>

							<div
								class="w-full mt-8 flex flex-col sm:flex-row items-center sm:justify-center gap-4">
								<p
									class="text-center text-muted-foreground">
									Forgot your password?
								</p>
								<NuxtLink
									to="/password-reset"
									class="text-info hover:underline dark:hover:text-white focus-visible:outline-2 focus-visible:outline-info-600 transition-all focus-visible:bg-info-100 dark:focus-visible:bg-info-500/20 dark:focus-visible:text-white duration-100 ease-in-out">
									Reset your password
								</NuxtLink>
							</div>

							<div
								class="w-full mt-5 flex flex-col sm:flex-row items-center sm:justify-center gap-4">
								<p
									class="text-center text-muted-foreground">
									Don't have an account?
								</p>
								<NuxtLink
									to="/register"
									class="text-info hover:underline dark:hover:text-white focus-visible:outline-2 focus-visible:outline-info-600 transition-all focus-visible:bg-info-100 dark:focus-visible:bg-info-500/20 dark:focus-visible:text-white duration-100 ease-in-out">
									Sign Up
								</NuxtLink>
							</div>
						</template>

						<template #admin-login>
							<div class="space-y-4 my-8">
								<h1
									class="text-center text-2xl sm:text-3xl font-bold text-foreground">
									Admin Access
								</h1>
								<p
									class="text-justify sm:text-center text-muted-foreground">
									Manage platform content and data.
								</p>
							</div>

							<UForm
								@submit="AdminLoginFormSubmit"
								:schema="AdminLoginSchema"
								:state="adminState"
								class="flex flex-col gap-8">
								<UFormField
									label="Admin Email"
									name="adminEmail"
									:ui="{
										root: 'min-w-full',
										labelWrapper:
											'justify-center sm:justify-start',
									}">
									<UInput
										type="email"
										v-model="adminState.adminEmail"
										size="xl"
										color="info"
										placeholder="Enter admin email"
										class="w-full" />
								</UFormField>

								<UFormField
									label="Admin Password"
									name="adminPassword"
									:ui="{
										root: 'min-w-full',
										labelWrapper:
											'justify-center sm:justify-start',
									}">
									<UInput
										placeholder="Enter password"
										:type="
											showPassword ? 'text' : 'password'
										"
										v-model="adminState.adminPassword"
										size="xl"
										color="info"
										:ui="{
											root: 'w-full',
											trailing: 'pe-1',
										}">
										<template #trailing>
											<UButton
												color="info"
												variant="link"
												size="lg"
												:icon="
													showPassword
														? 'i-lucide-eye-off'
														: 'i-lucide-eye'
												"
												:aria-label="
													showPassword
														? 'Hide password'
														: 'Show password'
												"
												:aria-pressed="showPassword"
												aria-controls="password"
												@click="
													() => {
														showPassword = !showPassword;
													}
												"
												:ui="{
													base: 'group cursor-pointer focus-visible:bg-info/20 transition-all duration-200 ease-in-out hover:bg-info/20',
													leadingIcon:
														'dark:group-hover:text-white dark:group-focus:text-white transition-all duration-200 ease-in-out',
												}" />
										</template>
									</UInput>
								</UFormField>
								<UButton
									label="Log In"
									size="xl"
									color="info"
									type="submit"
									:ui="{
										base: 'cursor-pointer dark:text-gray-200 mt-4',
									}"
									block />
							</UForm>
						</template>
					</UTabs>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
import type { FormSubmitEvent } from "@nuxt/ui";
import * as z from "zod";
import { ModalsPendingModal } from "#components";
const toast = useToast();
const store = useLoungeGetAppStore();
const LoginButtonDisabled: Ref<boolean>=ref(false);
const modal = useOverlay().create(ModalsPendingModal);

const UserLoginSchema = z.object({
	email: z.email("Please enter a valid email address"),

	password: z
		.string()
		.min(8, "Password must be at least 8 characters"),
});

type UserLoginSchema = z.output<typeof UserLoginSchema>;

const AdminLoginSchema = z.object({
	adminEmail: z.email("Please enter a valid email address"),
	adminPassword: z
		.string()
		.trim()
		.regex(
			/^[A-Za-z]+@[0-9]+$/i,
			"Admin Password must be letters followed by '@' and then digits",
		)
		.min(8, "Admin Passowrd must be atleast 8 characters")
		.max(32, "Admin Passowrd must be atmost 32 characters"),
});

type AdminLoginSchema = z.output<typeof AdminLoginSchema>;

const isMediumOrAbove = useMediaQuery(
	"(min-width: 640px)",
	{
		ssrWidth: 640, // Will enable SSR mode and render like if the screen was 768px wide
	},
);

const deviceOrientation = computed(() =>
	isMediumOrAbove.value ? "horizontal" : "vertical",
);

const items = [
	{
		label: "Login As User",
		icon: "i-lucide-user",
		slot: "user-login",
	},
	{
		label: "Login As Admin",
		icon: "material-symbols:key-outline",
		slot: "admin-login",
	},
];

const userState: Ref<UserLoginSchema> = ref({
	email: "",
	password: "",
});

const adminState: Ref<AdminLoginSchema> = ref({
	adminEmail: "",
	adminPassword: "",
});

const showPassword = ref(false);

const UserLoginFormSubmit = async (
	e: FormSubmitEvent<any>,
) => {
	LoginButtonDisabled.value=true;
	modal.open();
	await useClientSideFetch<any>("/accounts/login-user/", {
		method: "POST",
		body: userState.value,
		async onResponse({ response }) {
			if (response.ok) {
				const responseData = response._data;
				if (Number(responseData.user.role.role_id)===1) {
					modal.close();
					toast.add({
						title:
							"Please use the 'Login as Admin' tab to login",
						icon: "material-symbols:warning-outline",
						color: "warning",
						duration: 5000,
					});
					userState.value={
						email: "",
						password: ""

					}
				} else {
					await store.hydrateStoreFromResponse(
						responseData,
					);
					modal.close()
					toast.add({
						title:
							"Login Successful! Redirecting you in 5 seconds...",
						icon: "material-symbols:check-circle",
						color: "success",
						duration: 5000,
					});

					setTimeout(() => {
						navigateTo(
							`/profile/${responseData.user.profile_id}`,
						);
					}, 5000);
				}
				LoginButtonDisabled.value = false;
			}
		},
		onResponseError({ response }) {
			if (!response.ok) {
				modal.close();
				toast.add({
					title: `Login Failed!`,
					description: `${response._data.message[0] || "Unknown error"}`,
					color: "error",
					duration: 5000,
				});
				LoginButtonDisabled.value = false;
			}
		},
	});
};

const AdminLoginFormSubmit = async (
	e: FormSubmitEvent<any>,
) => {
	LoginButtonDisabled.value = true;

	// Admin-side authentication has multiple use cases:
	// what if admin user enters a wrong email?
	// what if admin user enters wrong password

	// Our custom $apiFetch can handle all these use cases, but it is very tedious to manage these use cases, while still providing the core function of it, which
	// is to check retry on access token expiry. Hence, we are using the normal $fetch here.

	await $fetch<any>(
		`${useRuntimeConfig().public.apiBase}/accounts/login-admin/`,
		{
			method: "POST",
			body: adminState.value,
			credentials: "include",
			async onResponse({ response }) {
				if (response.ok) {
					const responseData = response._data;
					await store.hydrateStoreFromResponse(
						responseData.user,
					);
					toast.add({
						title:
							"Login Successful! Redirecting you in 5 seconds...",
						icon: "material-symbols:check-circle",
						color: "success",
						duration: 5000,
					});

					setTimeout(() => {
						navigateTo(`/admin/dashboard/`);
					}, 5000);
					LoginButtonDisabled.value = false;
				}
			},
			onResponseError({ response }) {
				console.log("🔥 LOGIN onResponseError");
				console.log(response.status);
				console.log(response._data);
				if (!response.ok) {
					toast.add({
						title: `Login Failed!`,
						description: `${response._data.detail || "Unknown error"}`,
						color: "error",
						duration: 5000,
					});
					LoginButtonDisabled.value = false;
				}
			},
		},
	);
};
</script>

<style scoped></style>
