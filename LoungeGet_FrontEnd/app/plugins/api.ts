export default defineNuxtPlugin(() => {
	const token=useCookie('auth_token');

	const apiFetch = $fetch.create({
		baseURL: useRuntimeConfig().public.apiBase,

		onRequest({options}) {
			
			if (token.value) {
				options.headers = options.headers || {};
				const headers = new Headers(options.headers);
				headers.set(
					"Authorization",
					`Bearer ${token.value}`,
				);
				options.headers=headers;
			};
			options.credentials="include";
		},

		async onResponseError({ response }) {
			if (response.status === 401) {
				token.value = null;

				await useNuxtApp().runWithContext(() =>
					navigateTo("/login"),
				);
			}
		},
	});

	return { provide: { apiFetch } };
});
