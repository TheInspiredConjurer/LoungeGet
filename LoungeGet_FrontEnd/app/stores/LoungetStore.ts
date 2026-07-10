import { defineStore } from "pinia";
import type { CookieRef } from "#app";

interface State {
	access: null|string;
	isAuthenticated: boolean;
	user: {
		user_id: null | string;
		email: null | string;
		is_email_verified: null | boolean;
		role: { role_id: null | number; role: null | string };
		profile: {
			profile_id: null | string;
			profile_picture: null | string;
			first_name: null | string;
			middle_name: null | string;
			last_name: null | string;
			about: null | string;
		};
	};
}

interface ProfileCookie {
	isAuthenticated: boolean;
	user_id: null | string;
	email: null | string;
	is_email_verified?: null | boolean;
	role_id: number | null;
	role_name: null | string;
	profile_id?: null | string;
	profile_picture?: null | string;
	first_name?: null | string;
	middle_name?: null | string;
	last_name?: null | string;
	profile_name?: null | string;
	profile_about?: null | string;
}

export const useLoungeGetAppStore = defineStore(
	"LoungeGetApp",
	{
		state: (): State => {
			return {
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
			async persistToStorageandHydrateStore(state: any) {
				this.isAuthenticated=true;
				this.access = state.access

				this.user.user_id = state.user.user_id;
				this.user.email = state.user.email;
				this.user.is_email_verified =
					state.user.is_email_verified;

				this.user.role.role_id = state.role.role_id;
				this.user.role.role = state.role.role;

				this.user.profile.profile_id =
					state.user_profile_id;
				this.user.profile.profile_picture =
					state.user_profile_picture || null;
				this.user.profile.first_name =
					state.first_name.trim();
				this.user.profile.middle_name = (
					state.middle_name ? state.middle_name + " " : ""
				).trim();
				this.user.profile.last_name =
					state.last_name.trim();
				this.user.profile.about = state.about;

				const profileCookie: CookieRef<ProfileCookie> =
					useCookie("user_profile", {
						maxAge: 60 * 60 * 24 * 7, // 1 week
						sameSite: "strict",
						secure: true,
					});

				profileCookie.value = {
					isAuthenticated: true,
					user_id: this.user.user_id,
					email: this.user.email,
					is_email_verified: this.user.is_email_verified,
					role_id: this.user.role.role_id,
					role_name: this.user.role.role,
					profile_id: this.user.profile.profile_id,
					first_name: this.user.profile.first_name,
					middle_name: this.user.profile.middle_name,
					last_name: this.user.profile.last_name,
					profile_name:
						this.user.profile.first_name +
						this.user.profile.middle_name +
						this.user.profile.last_name,
					profile_picture:
						this.user.profile.profile_picture,
				};
			},

			async restoreFromStorageandHydrateStore() {
				const profileCookie =
					useCookie<any>("user_profile");

				if (!profileCookie.value) {
					this.isAuthenticated = false;
					return;
				}

				const data=profileCookie.value;
				this.isAuthenticated =
					data.isAuthenticated??false;
				this.user.user_id = data.user_id ?? null;
				this.user.email = data.email ?? "";
				this.user.is_email_verified =
					data.is_email_verified ?? false;

				this.user.role.role_id = data.role_id ?? null;
				this.user.role.role = data.role_name ?? "";

				this.user.profile.profile_id =
					data.profile_id ?? null;
				this.user.profile.first_name =
					data.first_name;
				this.user.profile.middle_name =
					data.middle_name;
				this.user.profile.last_name =
					data.last_name;
				this.user.profile.profile_picture =
					data.profile_picture ?? null;
			},

			async logout() {
				this.isAuthenticated=false;
				this.access=null;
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

				const profileCookie = useCookie("user_profile");
				profileCookie.value = null; // Deletes the cookie
			},
		},
	},
);
