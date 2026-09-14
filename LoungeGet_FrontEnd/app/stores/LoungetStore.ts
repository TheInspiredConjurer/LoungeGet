import { defineStore } from "pinia";
import type { LoginResponse } from "~/types/auth";
import type { State } from "~/types/store";

export const useLoungeGetAppStore = defineStore(
	"LoungeGetApp",
	{
		state: (): State => {
			return {
				isAuthInitialized: false,
				access: null,
				isAuthenticated: false,
				user: {
					user_id: null,
					email: null,
					is_email_verified: null,
					role: { role_id: null, role: null },
					profile: {
						profile_id: null,
						profile_picture: null,
						first_name: null,
						middle_name: null,
						last_name: null,
						about: null,
					},
				},
			};
		},
		

		actions: {
			async hydrateStoreFromResponse(payload: LoginResponse) {
				this.isAuthInitialized=true;
				this.isAuthenticated = true;
				this.access = payload.access;

				Object.assign(this.user, {
					user_id: payload.user.user.user_id,
					email: payload.user.user.email,
					is_email_verified:
						payload.user.user.is_email_verified,
				});
				Object.assign(this.user.role, payload.user.role);

				Object.assign(this.user.profile, {
					profile_id: payload.user.user_profile_id,
					first_name: payload.user.first_name,
					middle_name: payload.user.middle_name,
					last_name: payload.user.last_name,
					about: payload.user.about,
					profile_picture:
						payload.user.user_profile_picture,
				});
			},

			

			async logout() {
				this.isAuthenticated = false;
				this.access = null;
				this.user = {
					user_id: null,
					email: "",
					is_email_verified: false,
					role: { role_id: null, role: "" },
					profile: {
						profile_id: null,
						first_name: "",
						middle_name: "",
						last_name: "",
						profile_picture: null,
						about: "",
					},
				};
				this.isAuthInitialized=false;

				const profileCookie = useCookie("user_profile");
				profileCookie.value = null; // Deletes the cookie
			},
		},
	},
);
