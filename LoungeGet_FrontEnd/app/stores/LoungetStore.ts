import { defineStore } from "pinia";
import type {ProfileResponse} from "~/types/auth";
import type { State } from "~/types/store";

export const useLoungeGetAppStore = defineStore(
	"LoungeGetApp",
	{
		state: (): State => {
			return {
				isAuthInitialized: false,
				access: null,
				isAuthenticated: false,
				profile: {
					profile_id: null,
					profile_picture: null,
					first_name: null,
					middle_name: null,
					last_name: null,
					about: null,
					user: {
						user_id: null,
						email: null,
						is_email_verified: null,
					},
					role: [{ id: null, name: null }],	
				},
			};
		},
		

		actions: {
			async hydrateStoreFromResponse(userInfo: ProfileResponse, accessToken: string) {
				this.profile=userInfo;
				this.access = accessToken;
				this.isAuthInitialized=true;
				this.isAuthenticated=true;
			},

			

			async logout() {
				this.isAuthenticated = false;
				this.access = null;
				this.profile = {
					profile_id: null,
					profile_picture: null,
					first_name: null,
					middle_name: null,
					last_name: null,
					about: null,
					user: {
						user_id: null,
						email: null,
						is_email_verified: null,
					},
					role: [{id: null, name: null}],	
				};
				this.isAuthInitialized=false;

				const profileCookie = useCookie("user_profile");
				profileCookie.value = null; // Deletes the cookie
			},
		},
	},
);
