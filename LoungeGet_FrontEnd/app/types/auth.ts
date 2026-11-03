export interface RoleResponse {
	role_id: number;
	role: string;
}

export interface UserResponse {
	user_id: string;
	email: string;
	is_email_verified: boolean;
}

export interface ProfileResponse {
	user_profile_id: string;
	user_profile_picture: string | null;
	first_name: string;
	middle_name: string | null;
	last_name: string;
	about: string | null;

	user: UserResponse;
	role: RoleResponse;
}

export interface LoginResponse {
	message: string;
	access: string;
	user: ProfileResponse;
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
