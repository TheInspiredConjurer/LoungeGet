export type Country={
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
};
