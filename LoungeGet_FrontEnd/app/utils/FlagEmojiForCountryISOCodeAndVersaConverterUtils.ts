import { COMPLETE_COUNTRY_DATA } from "~~/data/country_Isoalpha2code_map";
type Country = { name: string; "alpha-2": string };

export const COUNTRY_MAP: Record<string, string> =
	COMPLETE_COUNTRY_DATA.reduce(
		(acc: Record<string, string>, country: Country) => {
			acc[country["alpha-2"]] = country.name;
			return acc;
		},
		{},
	);

export const getFlagEmojiFromISOAlpha2Code = (
	code: string,
): string => {
	if (!code) return "";

	return code
		.toUpperCase()
		.replace(/./g, (char) =>
			String.fromCodePoint(127397 + char.charCodeAt(0)),
		);
};

export const getCountryNameFromISOAlpha2Code = (
	code: string,
): string => {
	if (!code) return "—";

	return COUNTRY_MAP[code.toUpperCase()] ?? "Unknown";
};
