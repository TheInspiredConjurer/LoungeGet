export interface LoginResponse {
	message: string;
	access: string;
	data: {
		first_name: string;
		middle_name: string | null;
		last_name: string;
		user_profile_picture: string | null;
		user_profile_id: string;
		user: {
			user_id: string;
			email: string;
			is_email_verified: boolean;
		};
	};
}

export interface RegistrationResponse {
	message: string;
	data: {
		first_name: string;
		middle_name: string | null;
		last_name: string;
		user_profile_picture: string | null;
		user_profile_id: string;
		user: {
			user_id: string;
			email: string;
			is_email_verified: boolean;
		};
	};
}

export type User = {
	isAuthenticated: Boolean;
	user: {
		user_id: string;
		email: string;
		is_email_verified: boolean;
		profile: {
			profile_id: string;
			profile_picture: string;
			name: string;
		};
	};
};

export type CookieUser = {
	isAuthenticated: Boolean;
	user_id: string;
	email: string;
	is_email_verified: boolean;
	profile_id: string;
	profile_picture: string;
	name: string;
};

export type ProfileEdit = {
	user: {
		user_id: null | string;
		email: null | string;
		is_email_verified: null | boolean;
		role: {
			role_id: null | number;
			role: null | string;
		};
		profile: {
			profile_id: null | string;
			profile_picture: null | string;
			first_name: null | string;
			middle_name: null | string;
			last_name: null | string;
			about: null | string;
		};
	};
};
