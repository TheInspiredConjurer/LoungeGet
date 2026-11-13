export default defineNuxtPlugin(async () => {
	const store = useLoungeGetAppStore();
	const { resolveAuthReady } = useAuthInitialization();

	try {
		const refreshResponse = await $fetch<{
			access: string;
		}>("/accounts/token-refresh/", {
			baseURL: useRuntimeConfig().public.apiBase,
			method: "POST",
			credentials: "include",
		});


		const response: any = await $fetch(
			"/accounts/profile/me/",
			{
				baseURL: useRuntimeConfig().public.apiBase,
				headers: new Headers({
					Authorization: `Bearer ${refreshResponse.access}`,
				}),
			},
		);
		store.hydrateStoreFromResponse(response.info, refreshResponse.access)
	} catch {
		store.$reset();
	} finally {
		resolveAuthReady();
	}
});
