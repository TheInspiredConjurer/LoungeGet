export default defineNuxtRouteMiddleware(async (to) => {

	const store=useLoungeGetAppStore();
	
	const hasProfile = !!store.profile?.profile_id;

	const role=store.profile.role[0]?.name;

	if (to.path.startsWith("/admin") && role !== "ADMIN" && import.meta.server) {return;}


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
