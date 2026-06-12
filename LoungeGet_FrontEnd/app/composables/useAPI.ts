// app/composables/useAPI.ts
import type { UseFetchOptions } from "nuxt/app";

export function useAPI<T>(
	url: string | (() => string),
	options: UseFetchOptions<T> = {},
) {
	const { $apiFetch } = useNuxtApp();

	return useFetch(url, {
		$fetch: $apiFetch as typeof $fetch,
		...options,
	});
}
