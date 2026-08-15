export default defineNuxtRouteMiddleware((to, from) => {
	const store = useLoungeGetAppStore();

	const hasProfile: boolean =
		!!store.user?.profile?.profile_id;
	const role: string | null = store.user?.role?.role;

	if (to.path === "/login" && hasProfile) {
		return navigateTo("/", { replace: true });
	}

	if (to.path.startsWith("/profile") && !hasProfile) {
		return navigateTo("/login", { replace: true });
	}

	if (to.path.startsWith("/admin") && role !== "ADMIN") {
		return navigateTo("/", { replace: true });
	}
});
