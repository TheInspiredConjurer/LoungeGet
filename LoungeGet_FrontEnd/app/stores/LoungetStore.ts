import { defineStore } from "pinia";

interface State {
	isAuthenticated: boolean;
	user: {
		user_id: null | string;
		email?: null | string;
		is_email_verified?: null | boolean;
		role: { role_id: null | number; role: null | string };
		profile: {
			profile_id?: null | string;
			profile_picture?: null | string;
			name?: null | string;
			about?: null | string;
		};
	};
}

export const useLoungeGetAppStore = defineStore(
	"LoungeGetApp",
	{
		state: (): State => {
			return {
				isAuthenticated: false,
				user: {
					user_id: null,
					email: null,
					is_email_verified: null,
					role: { role_id: null, role: null },
					profile: {
						profile_id: null,
						profile_picture: null,
						name: null,
						about: null,
					},
				},
			};
		},

		actions: {
			async persistToStorageandHydrateStore(state: any) {
				this.isAuthenticated = true;
				this.user.user_id = state.user.user_id;
				this.user.email = state.user.email;
				this.user.is_email_verified =
					state.user.is_email_verified;
				this.user.profile.profile_id =
					this.user.role.role_id = state.role.role_id;
				this.user.role.role = state.role.role;
				this.user.profile.profile_id =
					state.user_profile_id;
				this.user.profile.profile_picture =
					state.user_profile_picture;
				this.user.profile.name = `${state.first_name} ${state.middle_name ?? ""} ${state.last_name}`;
				this.user.profile.about = state.about;
				localStorage.setItem(
					"isAuthenticated",
					true.toString(),
				);
				localStorage.setItem(
					"user_id",
					`${state.user.user_id}`,
				);
				localStorage.setItem(
					"email",
					`${state.user.email}`,
				);
				localStorage.setItem(
					"is_email_verified",
					state.user.is_email_verified!.toString(),
				);
				localStorage.setItem(
					"role_id",
					`${state.role.role_id}`,
				);
				localStorage.setItem("role", `${state.role.role}`);
				localStorage.setItem(
					"profile_id",
					`${state.user_profile_id}`,
				);
				localStorage.setItem(
					"profile_name",
					`${this.user.profile.name}`,
				);
				if (state.user_profile_picture) {
					localStorage.setItem(
						"profile_picture",
						state.user_profile_picture,
					);
				} else {
					localStorage.removeItem("profile_picture");
				}
			},

			async restoreFromStorageandHydrateStore() {
				this.isAuthenticated =
					localStorage.getItem("isAuthenticated") ===
					"true";
				this.user.user_id = localStorage.getItem("user_id");
				this.user.email = localStorage.getItem("email");
				this.user.profile.profile_id =
					localStorage.getItem("profile_id");
				this.user.profile.name =
					localStorage.getItem("profile_name");
				this.user.profile.profile_picture =
					localStorage.getItem("profile_picture");
				this.user.is_email_verified =
					localStorage.getItem("is_email_verified") ===
					"true";
			},
		},
	},
);
