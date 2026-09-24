export type Airport = {
	airport_id: number;
	ourairports_id: number;
	ident: string;
	iata_code?: string;
	gps_code?: string;
	name: string;
	country: {geoname_id: number; name: string};
	city: {geoname_id: number; name: string};
	subdivision: {geoname_id: number; name: string};
	elevation_in_feet: number;
	latitude: number;
	longitude: number;
	airport_type: string;
	scheduled_service: boolean;
	wikipedia_url?: string;
	home_url?: string;
};
