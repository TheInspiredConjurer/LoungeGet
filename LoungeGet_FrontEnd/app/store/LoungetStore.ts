interface State {
	isAuthenticated: Ref<boolean>;
	user: Ref<{
		user_id: undefined | string;
		email: undefined | string;
		is_email_verified: undefined | boolean;
		profile: {
			profile_id: undefined | string;
			profile_picture: undefined | string;
			name: undefined | string;
		};
	}>;
}

export const useLoungeGetAppStore = defineStore(
	"LoungeGetApp",
	(): State => {
		const isAuthenticated = ref(false);
		const user = ref({
			user_id: undefined,
			email: undefined,
			is_email_verified: undefined,
			profile: {
				profile_id: undefined,
        profile_picture: undefined,
        name: undefined,
			},
		});
		return { isAuthenticated, user };
	},
);
