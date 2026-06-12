interface State {
	isAuthenticated: boolean;
	user: {
		user_id: undefined | string;
		email: undefined | string;
		is_email_verified: undefined | boolean;
		profile: {
			profile_id: undefined | string;
			profile_picture: undefined | string;
			name: undefined | string;
		};
	};
}

export const useLoungeGetAppStore = defineStore("LoungeGetApp", {
	state: (): State => {
		return {
			isAuthenticated: false,
			user: {
				user_id: undefined,
				email: undefined,
				is_email_verified: undefined,
				profile: {
					profile_id: undefined,
					profile_picture: undefined,
					name: undefined,
				},
			},
		};
	},
});