export type ProfileEdit = {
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
};


export interface UserProfileState {
	profile_id: string | null;
	profile_picture: string | null;
	first_name: string | null;
	middle_name: string | null;
	last_name: string | null;
	about: string | null;
}

export interface UserState {
	user_id: string | null;
	email: string | null;
	is_email_verified: boolean | null;

	role: { role_id: number | null; role: string | null };

	profile: UserProfileState;
}
