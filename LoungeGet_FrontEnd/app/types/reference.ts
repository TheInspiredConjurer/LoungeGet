export type Country={
  id: number;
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
  geoname_id: number;
  name: string;
  country: {geoname_id: string, name: string};
  code?: string;
  ascii_name?: string;
};


export type City={
  geoname_id: number;
  name: string;
  country: {geoname_id: string, name: string};
  subdivision: {geoname_id: string, name: string};
  code?: string;
  ascii_name: string;
  latitiude: string;
  longitude: string;
  population: string;
  timezone: string;
  feature_code: string;
};


