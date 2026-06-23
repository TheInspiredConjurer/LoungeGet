export default defineNuxtRouteMiddleware((to, from) => {
  if (import.meta.server) return;
  console.log(document.cookie);
  const cookie:Ref<User>=useCookie("user_profile");
  
  if(to.path === '/login' && cookie.value?.user_id)
  // if(to.path  )
		// const token = localStorage.getItem("auth_token");
		// if (!token) return navigateTo("/login");
  console.log(cookie.value);
  console.log("user_id: ", cookie.value.user_id)
  console.log("from", from);
  console.log("to", to);
});
