<template>
	<div class="min-h-screen bg-linear-to-br from-background via-background to-muted/30 flex">
		<div
			class="hidden lg:flex lg:w-1/2 bg-linear-to-br from-info/10 via-info/5 to-background p-12 flex-col justify-center relative overflow-hidden">
			<!-- {/* Decorative elements */} -->
			<div class="absolute top-0 left-0 w-full h-full">
				<div class="absolute top-20 left-10 w-64 h-64 bg-info/10 rounded-full blur-3xl"></div>
				<div class="absolute bottom-20 right-10 w-80 h-80 bg-info/10 rounded-full blur-3xl"></div>
			</div>

			<div class="relative z-10 max-w-md mx-auto">
				<NuxtLink to="/"
					class="flex items-center gap-2 mb-12 focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-info focus-visible:bg-info/10 dark:focus-visible:outline-none dark:focus-visible:ring-1 dark:focus-visible:bg-info/5 transition-all duration-200 ease-in-out">
					<div class="bg-info/10 rounded-lg p-2">
						<NuxtImg src="/onlyplane.png" alt="LoungeGet logo" class="size-6 text-info" fit="cover" placeholder />
					</div>
					<span class="text-2xl font-bold text-foreground">LoungeGet</span>
				</NuxtLink>

				<h1 class="text-4xl font-bold text-foreground mb-4">
					Join the Smarter Way to Travel
				</h1>
				<p class="text-lg text-muted-foreground mb-10">
					Unlock access to premium airport lounges and make
					every journey more comfortable.
				</p>

				<!-- {/* Benefits List */} -->
				<div class="space-y-4">
					<template v-for="(benefit, index) in benefits" :key="index">
						<div class="flex items-center gap-3">
							<div class="shrink-0 size-6 rounded-full bg-info/20 flex items-center justify-center">
								<UIcon name="material-symbols:check" class="size-4 text-info" />
							</div>
							<span class="font-bold text-info dark:text-white">{{benefit}}</span>
						</div>
					</template>
				</div>

				<!-- {/* Testimonial */} -->
				<div class="mt-12 p-6 bg-card/50 backdrop-blur-sm rounded-2xl border border-border/50">
					<p class="text-muted-foreground italic mb-4">
						"LoungeGet transformed how I travel. Finding the
						perfect lounge is now effortless!"
					</p>
					<div class="flex items-center gap-3">
						<UAvatar alt="James D." size="md" class="bg-info/15 dark:bg-gray-300" :ui="{
							fallback: 'font-bold dark:text-blue-600',
						}" />
						<div>
							<p class="text-sm font-medium text-foreground">
								James D.
							</p>
							<p class="text-xs text-muted-foreground">
								Frequent Traveler
							</p>
						</div>
					</div>
				</div>
			</div>
		</div>

		<!-- {/* Right Side - Form */} -->
		<div class="w-full lg:w-1/2 flex items-center justify-center p-6 sm:p-12">
			<div class="w-full max-w-md">
				<!-- {/* Mobile Logo */} -->
				<div class="lg:hidden flex items-center justify-center gap-2 mb-8">
					<NuxtLink to="/" class="flex items-center gap-2">
						<div class="bg-info/20 rounded-lg p-2">
							<UIcon name="mdi:airplane" class="size-6 text-blue-500" />
						</div>
						<span class="text-2xl font-bold text-foreground">LoungeGet</span>
					</NuxtLink>
				</div>

				<!-- {/* Form Header */} -->
				<div class="text-center mb-8">
					<h2 class="text-2xl sm:text-3xl font-bold text-foreground mb-2">
						Create Your LoungeGet Account
					</h2>
					<p class="text-muted-foreground">
						Discover premium airport lounges, amenities, and
						real traveler reviews worldwide.
					</p>
				</div>

				<!-- {/* Registration Form */} -->
				<UForm @submit="handleRegistration" :schema="UserRegisterSchema" :state="UserFormData"
					class="my-4 flex flex-col gap-10 items-center">
					<UFormField label="First Name" name="firstName" class="min-w-full">
						<UInput v-model="UserFormData.firstName" type="text" size="xl" color="info" placeholder="Enter first name"
							class="w-full" />
					</UFormField>

					<UFormField label="Middle Name" name="middleName" class="min-w-full">
						<UInput v-model="UserFormData.middleName" type="text" size="xl" color="info" placeholder="Enter middle name"
							class="w-full" />
					</UFormField>

					<UFormField label="Last Name" name="lastName" class="min-w-full">
						<UInput v-model="UserFormData.lastName" type="text" size="xl" color="info" placeholder="Enter last name"
							class="w-full" />
					</UFormField>

					<UFormField label="Email Address" name="email" class="min-w-full">
						<UInput v-model="UserFormData.email" type="email" size="xl" color="info" placeholder="Enter your email"
							class="w-full" />
					</UFormField>

					<UFormField label="Password" name="password" class="min-w-full">
						<UInput v-model="UserFormData.password" placeholder="Create a password"
							:type="showPassword? 'text':'password'" size="xl" color="info" :ui="{root: 'w-full', trailing: 'pe-1'}">
							<template #trailing>
								<UButton color="info" variant="link" size="lg" :icon="showPassword
									? 'i-lucide-eye-off'
									:'i-lucide-eye'
									" :aria-label="showPassword
										? 'Hide password'
										:'Show password'
										" :aria-pressed="showPassword" aria-controls="password" @click="
											() => {
												showPassword=!showPassword;
											}
										" , :ui="{
											base: 'group cursor-pointer focus-visible:bg-info/20 transition-all duration-200 ease-in-out hover:bg-info/20',
											leadingIcon:
												'dark:group-hover:text-white dark:group-focus:text-white transition-all duration-200 ease-in-out',
										}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField label="Confirm your Password" name="confirmPassword" class="min-w-full">
						<UInput v-model="UserFormData.confirmPassword" placeholder="Confirm your password" color="info" :type="showConfirmPassword? 'text':'password'
							" size="xl" :ui="{root: 'w-full', trailing: 'pe-1'}">
							<template #trailing>
								<UButton color="info" variant="link" size="lg" :icon="showConfirmPassword
									? 'i-lucide-eye-off'
									:'i-lucide-eye'
									" :aria-label="showConfirmPassword
										? 'Hide password'
										:'Show password'
										" :aria-pressed="showConfirmPassword" aria-controls="password" @click="
											() => {
												showConfirmPassword=
													!showConfirmPassword;
											}
										" :ui="{
											base: 'group cursor-pointer focus-visible:bg-info/20 transition-all duration-200 ease-in-out hover:bg-info/20',
											leadingIcon:
												'dark:group-hover:text-white dark:group-focus:text-white transition-all duration-200 ease-in-out',
										}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField name="TermsOfService" class="min-w-full">
						<div class="flex flex-col sm:flex-row items-center gap-1">
							<UCheckbox label="I agree to the" v-model="UserFormData.TermsOfService" size="xl" color="info"
								:ui="{base: 'rounded-full'}" />
							<NuxtLink to="/terms-and-conditions"
								class="text-info hover:underline dark:hover:text-white focus-visible:outline-2 focus-visible:outline-info-600 transition-all focus-visible:bg-info-100 dark:focus-visible:bg-info-500/20 dark:focus-visible:text-white duration-100 ease-in-out">
								Terms of Service</NuxtLink>
							<span>&</span>
							<NuxtLink to="/privacy-policy"
								class="text-info hover:underline dark:hover:text-white focus-visible:outline-2 focus-visible:outline-info-600 transition-all focus-visible:bg-info-100 dark:focus-visible:bg-info-500/20 dark:focus-visible:text-white duration-100 ease-in-out">
								Privacy Policy</NuxtLink>
						</div>
					</UFormField>

					<UButton label="Create Account" color="info" variant="solid" size="xl" type="submit" :ui="{
						label: 'cursor-pointer dark:text-gray-200',
					}" />
				</UForm>

				<!-- {/* Divider */} -->
				<div class="relative my-8">
					<div class="absolute inset-0 flex items-center">
						<div class="w-full border-t border-gray-300"></div>
					</div>

					<div class="relative flex justify-center text-sm">
						<span class="bg-white dark:bg-muted px-4 text-gray-500 dark:text-info">
							Or sign up with
						</span>
					</div>
				</div>

				<!-- {/* Social Login Buttons */} -->
				<div class="space-y-3">
					<UButton block label="Continue with Google" size="xl" icon="mingcute:google-fill" color="info"
						variant="outline" to="#" target="_blank" aria-label="Register with Google" :ui="{
							base: 'focus-visible:bg-info/20 group',
							leadingIcon: 'size-6 dark:text-gray-300',
							label:
								'text-md sm:text-xl dark:text-gray-300 group-hover:font-semibold group-focus:font-semibold transition-all duration-50 ease-in-out',
						}" />
					<UButton block label="Continue with Facebook" size="xl" icon="ic:baseline-facebook" color="info"
						variant="outline" to="#" target="_blank" aria-label="Register with Facebook" :ui="{
							base: 'focus-visible:bg-info/20 group',
							leadingIcon: 'size-6 dark:text-gray-300',
							label:
								'text-md sm:text-xl dark:text-gray-300 group-hover:font-semibold group-focus:font-semibold transition-all duration-50 ease-in-out',
						}" />
					<UButton block label="Continue with Instagram" size="xl" icon="mdi:instagram" color="info" variant="outline"
						to="#" target="_blank" aria-label="Register with Instagram" :ui="{
							base: 'focus-visible:bg-info/20 group',
							leadingIcon: 'size-6 dark:text-gray-300',
							label:
								'text-md sm:text-xl dark:text-gray-300 group-hover:font-semibold group-focus:font-semibold transition-all duration-50 ease-in-out',
						}" />
				</div>
				first
				<!-- {/* Login Link */} -->
				<p class="text-center mt-8 text-muted-foreground">
					Already have an account ?
					<NuxtLink to="/login"
						class="ms-3 text-info hover:underline dark:hover:text-white focus-visible:outline-2 focus-visible:outline-info-600 transition-all focus-visible:bg-info-100 dark:focus-visible:bg-info-500/20 dark:focus-visible:text-white duration-100 ease-in-out">
						Log in
					</NuxtLink>
				</p>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
import type {FormSubmitEvent} from "@nuxt/ui";
import * as z from "zod";
const showPassword: Ref<boolean>=ref(false);
const showConfirmPassword: Ref<boolean>=ref(false);
const toast=useToast();
import type {RegistrationResponse} from "~/types/auth.ts";

const UserRegisterSchema=z
	.object({
		firstName: z
			.string().trim()
			.min(2, "First name must be at least 2 characters"),
		middleName: z
			.string()
			.trim()
			.optional(),
		lastName: z
			.string().trim()
			.optional(),

		email: z.email("Please enter a valid email address"),

		password: z
			.string().trim()
			.min(8, "Password must be at least 8 characters"),

		confirmPassword: z.string().trim(),

		TermsOfService: z
			.boolean()
			.refine((val) => val===true, {
				message: "You must agree to the Terms of Service",
			}),
	})
	.superRefine((val, ctx) => {
		console.log(val)
		if ((val.middleName?.trim())&&(val.middleName.trim().length<=2)) {
			ctx.addIssue({
				code: "too_small",
				minimum: 2,
				origin: "string",
				inclusive: true,
				path: ["middleName"],
				message: "Middle Name, when present, must be at least 2 characters",
			});
		}
		if ((val.lastName?.trim())&&(val.lastName.trim().length<=2)) {
			ctx.addIssue({
				code: "too_small",
				minimum: 2,
				origin: "string",
				inclusive: true,
				path: ["lastName"],
				message: "Last Name, when present, must be at least 2 characters",
			});
		}
		if (val.password !== val.confirmPassword) {
			ctx.addIssue({
				code: "custom",
				origin: "string",
				inclusive: true,
				path: ["confirmPassword"],
				message: "Passwords do not match",
			});
		}
});

type UserRegisterSchema=z.output<
	typeof UserRegisterSchema
>;

const UserFormData: Ref<UserRegisterSchema>=ref({
	firstName: "",
	middleName: "",
	lastName: "",
	email: "",
	password: "",
	confirmPassword: "",
	TermsOfService: false,
});

const benefits: string[]=[
	"Discover lounges across global airports",
	"Compare amenities before you travel",
	"Read and share trusted reviews",
	"Get insider airport tips & updates",
];

async function handleRegistration(
	event: FormSubmitEvent<UserRegisterSchema>,
) {
	try {
		await useClientSideFetch<RegistrationResponse>(
			"/accounts/register/",
			{method: "POST", body: UserFormData.value},
		);
		toast.add({
			title:
				"Registration Successful! Redirecting in 5 seconds...",
			icon: "material-symbols:check-circle",
			color: "success",
		});

		setTimeout(() => {
			navigateTo("/login");
		}, 5000);
	} catch (e: any) {
		console.log(e);
		toast.add({
			title: `Registration Failed!`,
			description: `${e?.value?.data.email[0]||"Unknown error"}`,
			color: "error",
			duration: 5000,
		});
	}

	await useClientSideFetch<any>("/accounts/register/", {
		method: "POST",
		body: UserFormData.value,
		async onResponse({response}) {
			if (response.ok) {
				const responseData=response._data;
				console.log(responseData);
				toast.add({
					title:
						"Registration Successful! Redirecting in 5 seconds...",
					icon: "material-symbols:check-circle",
					color: "success",
				});

				setTimeout(() => {
					navigateTo("/login");
				}, 5000);
			}
		},
		onResponseError({response}) {
			if (!response.ok) {
				toast.add({
					title: `Registration Failed!`,
					description: `${response._data.message[0]||"Unknown error"}`,
					color: "error",
					duration: 5000,
				});
			}
		},
	});
}
</script>

<style scoped></style>
