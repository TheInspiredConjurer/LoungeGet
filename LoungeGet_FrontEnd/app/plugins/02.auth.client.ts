export default defineNuxtPlugin(async () => {
	const store = useLoungeGetAppStore();
	const { resolveAuthReady } = useAuthInitialization();

	try {
		const refreshResponse = await $fetch<{
			access: string;
			data: {
				about: string;
				first_name: string;
				middle_name: string;
				last_name: string;
				role: { role_id: number; role: string };
				user: {
					user_id: string;
					email: string;
					is_email_verified: boolean;
				};
			};
		}>("/accounts/token-refresh/", {
			baseURL: useRuntimeConfig().public.apiBase,
			method: "POST",
			credentials: "include",
		});

		store.access = refreshResponse.access;

		const userData: any = await $fetch(
			"/accounts/profile/me/",
			{
				baseURL: useRuntimeConfig().public.apiBase,
				headers: new Headers({
					Authorization: `Bearer ${store.access}`,
				}),
			},
		);
		store.$patch({
			access: refreshResponse.access,
			isAuthenticated: true,
			isAuthInitialized: true,
			user: {
					email: userData.data.user.email,
					is_email_verified: userData.data.user.is_email_verified,
					role: { id: userData.data.role[0].id, name: userData.data.role[0].name },
					profile: {
						profile_id: userData.data.profile_id,
						profile_picture: userData.data.profile_picture,
						first_name: userData.data.first_name,
						middle_name: userData.data.middle_name,
						last_name: userData.data.last_name,
						about: userData.data.about,
					},
				},
		});
	} catch {
		store.$reset();
	} finally {
		resolveAuthReady();
	}
});
