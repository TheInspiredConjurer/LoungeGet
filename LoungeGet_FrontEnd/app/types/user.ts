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


