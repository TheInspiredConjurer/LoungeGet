// // app/composables/useAPI.ts
import type { UseFetchOptions } from "nuxt/app";

export const useAPI = createUseFetch((callerOptions: UseFetchOptions<any>) => ({
	$fetch: useNuxtApp().$apiFetch as typeof $fetch,
	...callerOptions,
}));





// export async function useAPI<T>(
// 	url: string | (() => string),
// 	options: UseFetchOptions<T> = {},
// ) {
// 	const { $apiFetch } = useNuxtApp();

// 	return await useFetch(url, {
// 		$fetch: $apiFetch as typeof $fetch,
// 		...options,
// 	});
// }