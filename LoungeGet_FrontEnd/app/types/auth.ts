export interface RoleResponse {
	id: number;
	name: string;
}

export interface UserResponse {
	email: string;
	is_email_verified: boolean;
}

export interface ProfileResponse {
	profile_id: string;
	profile_picture: string|null;
	first_name: string;
	middle_name: string|null;
	last_name: string;
	about: string|null;

	user: UserResponse;
	role: RoleResponse;
}

export interface LoginResponse {
	message: string;
	access: string;
	profile: ProfileResponse;
}

export type LoginPayload={
	access: string;
	profile_id: Omit<ProfileResponse, "user,role">;
	first_name: Omit<ProfileResponse, "user,role">;
	middle_name: Omit<ProfileResponse, "user,role">;
	last_name: Omit<ProfileResponse, "user,role">;
	about: Omit<ProfileResponse, "user,role">;
	profile_picture: Omit<ProfileResponse, "user,role">;
	user: UserResponse;
	role: RoleResponse[];
}

export interface RegistrationResponse {
	message: string;
	data: {
		first_name: string;
		middle_name: string|null;
		last_name: string;
		user_profile_picture: string|null;
		user_profile_id: string;
		user: {
			user_id: string;
			email: string;
			is_email_verified: boolean;
		};
	};
}
