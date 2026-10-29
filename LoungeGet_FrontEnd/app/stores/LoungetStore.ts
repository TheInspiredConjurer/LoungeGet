import { defineStore } from "pinia";
import type { LoginResponse, LoginPayload } from "~/types/auth";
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
					email: null,
					is_email_verified: null,
					role: { id: null, name: null },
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
			async hydrateStoreFromResponse(payload: LoginPayload) {
				this.isAuthInitialized=true;
				this.isAuthenticated=true;
				this.access = payload.access;

				Object.assign(this.user, {
					email: payload.user.email,
					is_email_verified:
						payload.user.is_email_verified,
				});
				Object.assign(this.user.role, payload.role[0]);

				Object.assign(this.user.profile, {
					profile_id: payload.profile_id,
					first_name: payload.first_name,
					middle_name: payload.middle_name,
					last_name: payload.last_name,
					about: payload.about,
					profile_picture:
						payload.profile_picture,
				});

			},

			

			async logout() {
				this.isAuthenticated = false;
				this.access = null;
				this.user = {
					email: null,
					is_email_verified: false,
					role: { id: null, name: null },
					profile: {
						profile_id: null,
						first_name: null,
						middle_name: null,
						last_name: null,
						profile_picture: null,
						about: null,
					},
				};
				this.isAuthInitialized=false;

				const profileCookie = useCookie("user_profile");
				profileCookie.value=null; // Deletes the cookie
			},
		},
	},
);
