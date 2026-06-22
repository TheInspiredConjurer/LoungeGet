export default function useClientSideFetch() {
	const pending = ref(false);
	const error = ref<any>(null);

	const request = async <T>(
		url: string,
		options?: Parameters<typeof $fetch>[1],
	) => {
		pending.value = true;
		error.value = null;

		try {
			return await useNuxtApp().$apiFetch<T>(url, options);
		} catch (err) {
			error.value = err;
			throw err;
		} finally {
			pending.value = false;
		}
	};

	return { request, pending, error };
}
