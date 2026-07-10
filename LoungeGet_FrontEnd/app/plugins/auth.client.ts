export default defineNuxtPlugin(async () => {
	const store = useLoungeGetAppStore();

	try {
		const refreshResponse = await $fetch<{
			access: string;
		}>("/accounts/token-refresh/", {
			baseURL: useRuntimeConfig().public.apiBase,
			method: "POST",
			credentials: "include",
		});

		store.access = refreshResponse.access;
	} catch (error) {
		// no valid refresh cookie — user isn't logged in, that's fine
		store.access = null;
	}
});
