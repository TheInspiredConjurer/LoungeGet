export interface RoleResponse {
	id: number;
	name: string;
}

export interface UserResponse {
	user_id: string;
	email: string;
	is_email_verified: boolean;
}

export interface ProfileResponse {
	profile_id: string;
	profile_picture: string | null;
	first_name: string;
	middle_name: string | null;
	last_name: string;
	about: string | null;

	user: UserResponse;
	role: Array<RoleResponse>;
}

export interface LoginResponse {
	message: string;
	access: string;
	data: ProfileResponse;
}

export interface RegistrationResponse {
	message: string;
	data: {
		first_name: string;
		middle_name: string | null;
		last_name: string;
		user_profile_picture: string | null;
		profile_id: string;
		user: {
			user_id: string;
			email: string;
			is_email_verified: boolean;
		};
	};
}
