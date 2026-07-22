export default defineNuxtPlugin(async (nuxtApp) => {
	const { request, pending, error } = useClientSideFetch();
	console.log("Plugin Running...");
	const store = useLoungeGetAppStore();

	try {
		const refreshResponse = await request<{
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
		store.access=refreshResponse.access;

		const response: any = await request(
			"/accounts/profile/me/",
			{
				headers: new Headers({
					Authorization: `Bearer ${store.access}`,
				}),
			},
		);
		const newObj = Object.assign(store.$state, {
			access: refreshResponse.access,
			isAuthenticated: true,
			user: {
				user_id: response.data.user.user_id,
				email: response.data.user.email,
				is_email_verified:
					response.data.user.is_email_verified,
				role: {
					role_id: response.data.role.role_id,
					role: response.data.role.role,
				},
				profile: {
					profile_id: response.data.user_profile_id,
					profile_picture:
						response.data.user_profile_picture,
					first_name: response.data.first_name,
					middle_name: response.data.middle_name,
					last_name: response.data.last_name,
					about: response.data.about,
				},
			},
		});
		store.$patch(newObj);
	} catch (error) {
		// no valid refresh cookie — user isn't logged in, that's fine
		store.$reset();
		// store.access = null;
	}
});
