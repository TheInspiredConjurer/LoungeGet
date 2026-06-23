import type { CookieUser } from "@/types/main";

export default defineNuxtRouteMiddleware((to, from) => {
	const cookie: Ref<CookieUser | null> =
		useCookie("user_profile");
	if (to.path === "/login" && cookie.value?.user_id) {
		return navigateTo("/", { replace: true });
  }
  
});
