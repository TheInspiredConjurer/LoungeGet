export type Country={
  country_id: number;
  geoname_id: number;
  name: string;
  iso2: string;
  iso3?: string;
  iso_numeric?: string;
  capital: string;
  continent: string;
  area_sq_km: number;
  population: number;
  tld: string;
  currency_code: string;
  currency_name: string;
  phone_prefix: string;
  languages: string[];
  neighbours: string[];
  subdivision_count: number;
  city_count: number;
};


export type Subdivision={
  subdivision_id: number;
  geoname_id: number;
  name: string;
  country: string;
  cities_count: number;
  code?: string;
  ascii_name?: string;
};


export type City={
  geoname_id: number;
  name: string;
  ascii_name: string;
  latitiude: string;
  longitude: string;
  population: number;
  timezone: string;
  feature_code: string;
  country: string;
  subdivision: string|null;
};


export type CountryResponse={
  country_id: number;
  geoname_id: number;
  iso2: string;
  iso3: string;
  iso_numeric: number;
  name: string;
  continent: "AF"|"AN"|"AS"|"EU"|"NA"|"OC"|"SA";
  area_sq_km: number;
  CountryId?: number|undefined;
  capital?: string|undefined;
  population?: number|undefined;
  tld?: string|undefined;
  currency_code?: string|undefined;
  currency_name?: string|undefined;
  phone_prefix?: string|undefined;
  languages?: string[]|undefined;
  neighbours?: string[]|undefined;
};



export type SubdivisionResponse={
  subdivision_id: number;
  geoname_id: number;
  name: string;
  country: number;
  cities_count: number;
  code?: string;
  ascii_name?: string;
};

export type CityResponse={
  city_id: number;
  geoname_id: number;
  name: string;
  ascii_name: string;
  latitiude: number;
  longitude: number;
  population: number;
  timezone: string;
  feature_code: string;
  country: number;
  subdivision: number|undefined;
};

