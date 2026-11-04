

export interface State {
	isAuthInitialized: boolean;
	access: null | string;
	isAuthenticated: boolean;
	user: {
		user_id: null | string;
		email: null | string;
		is_email_verified: null | boolean;
		role: Array<{ id: null | number; name: null | string }>;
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

export interface ProfileCookie {
	isAuthenticated: boolean;
	user_id: null | string;
	email: null | string;
	is_email_verified?: null | boolean;
	role_id: number | null;
	role_name: null | string;
	profile_id?: null | string;
	profile_picture?: null | File | string;
	first_name?: null | string;
	middle_name?: null | string;
	last_name?: null | string;
	profile_name?: null | string;
	profile_about?: null | string;
}
