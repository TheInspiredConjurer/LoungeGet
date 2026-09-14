	import type {FetchOptions} from "ofetch";

	export default function useClientFetch<T>(
		url: string,
		options?: FetchOptions,
	): Promise<T> {
		return useNuxtApp().$apiFetch<T>(url, options as any);
	}
