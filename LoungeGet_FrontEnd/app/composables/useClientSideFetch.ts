	import type {FetchOptions} from "ofetch";
	import type { FetchError } from "ofetch";


	export default function useClientSideFetch() {
		const pending = ref(false);
		const error = ref<FetchError | null>(null);

		const request = async <T>(
			url: string,
			options?: FetchOptions,
		): Promise<T> => {
			pending.value = true;
			error.value = null;

			try {
				return await useNuxtApp().$apiFetch<T>(url, options as any);
			} catch (err) {
				error.value = err as FetchError;
				throw err;
			} finally {
				pending.value = false;
			}
		};

		return { request, pending, error };
	}
