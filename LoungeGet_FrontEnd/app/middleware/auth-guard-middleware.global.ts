export default defineNuxtRouteMiddleware((to, from) => {

	const store=useLoungeGetAppStore();

	const hasProfile=!!store.user?.profile?.profile_id;
	
	if (to.path === "/login" && hasProfile) {
		return navigateTo("/", { replace: true });
	}

	if (to.path.startsWith("/profile") && !hasProfile) {
		return navigateTo("/login", { replace: true });
	}
});
