export interface LoginResponse {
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


