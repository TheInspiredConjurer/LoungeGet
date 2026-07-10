import type { FetchContext, FetchResponse } from "ofetch";

export default defineNuxtPlugin(() => {
	const store = useLoungeGetAppStore();

	const apiFetch = $fetch.create({
		baseURL: useRuntimeConfig().public.apiBase,
		retry: 1,
		retryStatusCodes: [401],

		onRequest({ options }: FetchContext) {
			if (store.access) {
				options.headers = options.headers || {};
				const headers = new Headers(options.headers);
				headers.set(
					"Authorization",
					`Bearer ${store.access}`,
				);
				options.headers = headers;
			}
			options.credentials = "include";
		},

		async onResponseError(
			context: FetchContext & {
				response: FetchResponse<any>;
			},
		): Promise<void> {
			const { request, response } = context;

			const isRefreshCall =
				typeof request === "string" &&
				request.includes("/accounts/token-refresh/");

			if (response.status === 401 && !isRefreshCall) {
				try {
					const refreshResponse = await $fetch<{
						access: string;
					}>("/accounts/token-refresh/", {
						baseURL: useRuntimeConfig().public.apiBase,
						method: "POST",
						credentials: "include",
					});

					store.access = refreshResponse.access;
					// no manual retry — `retry: 1` + `retryStatusCodes: [401]`
					// makes ofetch re-run onRequest with the new token automatically
				} catch (refreshError) {
					store.$reset();
					await useNuxtApp().runWithContext(() =>
						navigateTo("/login"),
					);
				}
			}
		},
	});

	return { provide: { apiFetch } };
});
