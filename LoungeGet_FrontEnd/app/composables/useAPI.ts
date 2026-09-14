	import type { UseFetchOptions } from "nuxt/app";

	export const useAPI = createUseFetch(
		(callerOptions: UseFetchOptions<any>) => ({
			$fetch: useNuxtApp().$apiFetch as typeof $fetch,
			...callerOptions,
		}),
	);