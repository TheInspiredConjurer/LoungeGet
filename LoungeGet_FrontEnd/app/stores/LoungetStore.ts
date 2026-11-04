import { defineStore } from "pinia";
import type {LoginResponse} from "~/types/auth";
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
					role: [{ id: null, name: null }],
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
			async hydrateStoreFromResponse(payload:LoginResponse) {
				console.log("payload:\n", payload);
				this.isAuthInitialized=true;
				this.isAuthenticated = true;
				this.access = payload.access;

				Object.assign(this.user, {
					user_id: payload.data.user.user_id,
					email: payload.data.user.email,
					is_email_verified:
						payload.data.user.is_email_verified,
				});
				this.user.role=payload.data.role;

				Object.assign(this.user.profile, {
					profile_id: payload.data.profile_id,
					first_name: payload.data.first_name,
					middle_name: payload.data.middle_name,
					last_name: payload.data.last_name,
					about: payload.data.about,
					profile_picture:
						payload.data.profile_picture,
				});

				console.log(this.$state);
			},

			

			async logout() {
				this.isAuthenticated = false;
				this.access = null;
				this.user = {
					user_id: null,
					email: "",
					is_email_verified: false,
					role: [{ id: null, name: "" }],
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
