<template>
	<div
		class="min-h-screen bg-linear-to-br from-background via-background to-muted/30 flex items-center justify-center p-6">
		<div class="w-full max-w-md">
			<!-- Logo -->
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

			<!-- Card -->
			<div
				class="relative bg-card/70 backdrop-blur-xl dark:shadow-gray-100/20 rounded-2xl p-8 sm:p-10 shadow-xl">
				<!-- Header -->
				<div class="text-center mb-8">
					<h1
						class="text-2xl sm:text-3xl font-bold text-foreground mb-2">
						Forgot your password?
					</h1>
					<p class="text-muted-foreground">
						Enter the email associated with your account and
						we’ll send you a reset link.
					</p>
				</div>

				<!-- Form -->
				<UForm
					@submit="handleForgotPassword"
					:schema="ForgotPasswordSchema"
					:state="ForgotPasswordFormData"
					class="flex flex-col gap-8">
					<UFormField
						label="Email Address"
						name="email"
						class="min-w-full"
						:ui="{ labelWrapper: 'justify-center' }">
						<UInput
							v-model="ForgotPasswordFormData.email"
							type="email"
							size="xl"
							color="info"
							placeholder="Enter your email"
							class="w-full" />
					</UFormField>

					<UButton
						label="Send Reset Link"
						size="xl"
						color="info"
						type="submit"
						:ui="{
							base: 'cursor-pointer dark:text-gray-200 mt-4',
						}"
						block />
				</UForm>
				<!-- <p
					v-if="requestSubmitted"
					class="mt-5 text-center text-sm text-success">
					If an account exists for that email, a reset link has
					been sent.
				</p> -->
				<div class="w-full text-center mt-5">
					<NuxtLink
						to="/login"
						class="text-info hover:underline dark:hover:text-white focus-visible:outline-2 focus-visible:outline-info-600 transition-all focus-visible:bg-info-100 dark:focus-visible:bg-info-500/20 dark:focus-visible:text-white duration-100 ease-in-out">
						Back To Login
					</NuxtLink>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
import type { FormSubmitEvent } from "@nuxt/ui";
import { ModalsPendingModal } from "#components";
import * as z from "zod";
const toast = useToast();
const modal = useOverlay().create(ModalsPendingModal);

const ForgotPasswordSchema = z.object({
	email: z.email("Please enter a valid email address"),
});

type ForgotPasswordSchema = z.output<
	typeof ForgotPasswordSchema
>;
const ForgotPasswordFormData: Ref<ForgotPasswordSchema> =
	ref({ email: "" });

async function handleForgotPassword(
	event: FormSubmitEvent<any>,
) {
	try {
		modal.open();
		const response: any = await useClientSideFetch(
			"/accounts/password-reset/request/",
			{ method: "POST", body: { email: event.data.email } },
		);

		toast.add({
			title: "Reset Link Sent to email!",
			description: `${response.message}`,
			color: "success",
		});
		console.log(response);
		modal.close();
	} catch(error) {
		modal.close();
		console.log(error);
		// toast.add({
		// 	title: "Unable to send reset link",
		// 	description:
		// 		error.value?.data?.detail ||
		// 		"Please try again in a moment.",
		// 	color: "error",
		// });
	} finally {
		ForgotPasswordFormData.value.email = "";
	}
}
</script>

<style scoped></style>
