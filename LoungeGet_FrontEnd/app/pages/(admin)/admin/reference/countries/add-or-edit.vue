<template>
	<section id="country_add_or_edit" v-if="dataLoading">
		<SkeletonsIndividualEntityLoading />
	</section>
	<section id="country_add_or_edit" v-else>
		<UCard :ui="{root: 'min-h-full'}">
			<template #header>
				<div :class="[
					'w-full flex flex-col lg:flex-row gap-5',
					route.meta.editMode
						? 'justify-between'
						:'justify-center',
				]">
					<h1 :class="[
						'text-center font-semibold text-gray-900 dark:text-gray-200 truncate text-4xl sm:text-5xl',
						route.meta.editMode
							? 'lg:text-2xl'
							:'lg:text-5xl',
					]">
						{{
							route.meta.editMode
								? "Country Name here"
								:"Add Country"
						}}
					</h1>

					<UButton color="error" size="xl" label="Delete" type="button"
						leadingIcon="material-symbols:delete-forever-outline" :ui="{
							base: 'justify-center lg:justify-start cursor-pointer ',
						}" @click="deleteCountry(countryId)" v-if="route.meta.editMode" />
				</div>
			</template>

			<template #default>
				<UForm :schema="NewCountryAddSchema" :state="NewCountryFormData" @submit="handleAddNewCountry"
					ref="CountryFormRef" class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField label="Country ID" name="CountryId" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewCountryFormData.CountryId"
							placeholder="This field will be automatically populated. No value is needed to enter" color="info"
							size="xl" disabled class="w-full" />
					</UFormField>
					<UFormField label="Geoname ID" name="geonameId" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="NewCountryFormData.geonameId" placeholder="Enter Geoname ID" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.geonameId" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.geonameId=undefined; CountryFormRef?.clear('geonameId')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Country Name" name="name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="NewCountryFormData.name" placeholder="Enter country name" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.name=undefined; CountryFormRef?.clear('name')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="ISO 2 Code" name="iso2" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="NewCountryFormData.iso2" placeholder="Enter ISO 2 Code" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.iso2" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.iso2=undefined; CountryFormRef?.clear('iso2')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="ISO 3 Code" name="iso3" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="NewCountryFormData.iso3" placeholder="Enter ISO 3 Code" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.iso3" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.iso3=undefined; CountryFormRef?.clear('iso3')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="ISO Numeric Code (Optional)" name="iso_numeric" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="NewCountryFormData.iso_numeric" placeholder="Enter ISO Numeric Code" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.iso_numeric" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.iso_numeric=undefined; CountryFormRef?.clear('iso_numeric')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Continent Type" name="continent" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						{{NewCountryFormData.continent}}
						<USelectMenu v-model="NewCountryFormData.continent" size="xl" color="info" :items="ContinentTypesList" clear
							value-key="value" clear-icon="material-symbols:delete-forever-outline"
							icon="material-symbols:globe-uk-sharp" :search-input="{icon: 'i-lucide-search'}"
							placeholder="Select continent" class="w-full"
							@clear="() => {NewCountryFormData.continent=undefined; CountryFormRef?.clear('area_sq_km')}" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" />
					</UFormField>


					<UFormField label="Area (in sq. km.)" name="area_sq_km" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="NewCountryFormData.area_sq_km" placeholder="Enter Country area (in sq.km.)"
							color="info" size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.area_sq_km" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.area_sq_km=undefined; CountryFormRef?.clear('area_sq_km')}" />
							</template>
						</UInput>
					</UFormField>

					<!-- <UFormField label="Latitude" name="latitude" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewCountryFormData.latitude" placeholder="Enter latitude co-ordinates" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="Longitude" name="longitude" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewCountryFormData.longitude" placeholder="Enter longitude co-ordinates" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="GPS Code (optional)" name="gps_code" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewCountryFormData.gps_code" placeholder="Enter GPS Code" color="info" size="xl"
							class="w-full" />
					</UFormField>

					<UFormField label="Elevation (in feet)" name="elevation_in_feet" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewCountryFormData.elevation_in_feet" placeholder="Enter Elevation (in feet)" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="Country Type" name="countryType" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="NewCountryFormData.countryType" size="xl" color="info" :items="CountryTypesList" clear
							clear-icon="material-symbols:delete-forever-outline" :icon="NewCountryFormData.countryType?.icon"
							:search-input="{icon: 'i-lucide-search'}" placeholder="Select country type" class="w-full" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" />
					</UFormField>

					<UFormField label="Provides Scheduled Services?" name="providesScheduledServices" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<URadioGroup :ui="{
							fieldset: 'gap-20 justify-center lg:justify-start',

							item: 'items-center',

							container: 'size-10',
						}" v-model="NewCountryFormData.providesScheduledServices" :items="providesScheduledServicesOptions" color="info"
							orientation="horizontal" variant="list" size="xl" />
					</UFormField>


					<UFormField label="Wikipedia URL (optional)" name="wikipedia_url" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewCountryFormData.wikipedia_url" placeholder="Enter Wikipedia URL" color="info"
							size="xl" class="w-full" />
					</UFormField>
					<UFormField label="HomePage URL (optional)" name="home_url" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewCountryFormData.home_url" placeholder="Enter Home Page URL" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="Country Images" name="images" :ui="{
						root: 'col-span-12 lg:col-span-2',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UFileUpload multiple color="info" highlight size="xl" label="Add Images Here"
							description="JPG or PNG files only; max 10MB" dropzone interactive v-model="NewCountryFormData.images"
							accept="image/jpeg,image/png" />
					</UFormField> -->

					<div class="col-span-12 lg:col-span-2">
						<div class="w-full flex flex-col lg:flex-row gap-2 lg:justify-end">
							<UButton :label="route.meta.editMode? 'Update':'Submit'
								" color="success" variant="solid" size="xl" type="submit" class="justify-center" />

							<UButton label="Clear" color="warning" variant="solid" size="xl" type="button" @click="clearAllInputs"
								class="justify-center cursor-pointer" />
						</div>
					</div>
				</UForm>
			</template>
		</UCard>
	</section>
</template>

<script setup lang="ts">
import * as z from "zod";
import {useRoute} from "#app";
import type {Country} from "~/types/reference";
import type {FormErrorEvent, FormError, SelectItem, SelectMenuItem, FormSubmitEvent} from '@nuxt/ui'
import {FetchError} from "ofetch";
import {ModalsConfirmationModal, ModalsPendingModal} from "#components";

const modal=useOverlay().create(ModalsPendingModal);

const route=useRoute();
const countryId=Number(route.params.id);

if (route.meta.editMode) {
	useSeoMeta({
		title: () => `Editing (Insert Country name here)`,
	});
}
else {
	useSeoMeta({title: "Add New Country"});
}

definePageMeta({
	layout: "admin-facing",
});
const toast=useToast();
const CountryFormRef=useTemplateRef('CountryFormRef');
const dataLoading: Ref<boolean>=ref(false);
const referenceDataLoadingStatus: Ref<boolean>=ref(false);
const ContinentTypesList: Ref<SelectMenuItem[]>=ref([
	{
		label: 'Africa',
		value: 'AF',
	},
	{
		label: 'Antarctica',
		value: 'AN',
	},
	{
		label: 'Asia',
		value: 'AS',
	},
	{
		label: 'Europe',
		value: 'EU',
	},
	{
		label: 'North America',
		value: 'NA',
	},
	{
		label: 'Oceania',
		value: 'OC',
	},
	{
		label: 'South America',
		value: 'SA',
	},
]);


const NewCountryAddSchema=z.object({
	CountryId: z.coerce.number().optional(),
	geonameId: z.coerce.number("Geoname ID is required and must be a number").int("Geoname ID must be a natural number").positive("Geoname ID cannot be negative"),
	iso2: z
		.string("ISO2 code must be a string")
		.trim()
		.uppercase("ISO2 code must always be in uppercase")
		.length(3, "ISO2 code must be exactly 3 characters"),

	iso3: z
		.string("ISO3 code must be a string")
		.trim()
		.uppercase("ISO3 code must always be in uppercase")
		.length(3, "ISO3 code must be exactly 3 characters"),


	iso_numeric: z.coerce
		.number("ISO Numeric code must be a number").positive("ISO Numeric code cannot be negative").optional(),

	name: z
		.string("Country name must be a string")
		.trim()
		.min(2, "Country name must be at least 2 characters"),

	capital: z
		.string()
		.trim()
		.min(2, "Capital city name must be at least 2 characters"),

	continent: z.enum(["AF", "AN", "AS", "EU", "NA", "OC", "SA"], "Please choose an appropriate continent"),

	area_sq_km: z.coerce
		.number()
		.min(0)
		.max(9999999999999.99)
		.refine(
			(area) => Number.isInteger(area*100),
			{
				message: "Maximum 2 decimal places allowed",
			}
		),


	// subd: z
	// 	.object({
	// 		name: z.string(),
	// 		geoname_id: z.number().positive(),
	// 	})
	// 	.nullable(),

	// city: z
	// 	.object({
	// 		label: z.string(),
	// 		value: z.number().positive(),
	// 	})
	// 	.nullable(),
	// gps_code: z.string().uppercase().max(4, "GPS Code cannot exceed 4 characters").nullable(),

	// latitude: z
	// 	.string()
	// 	.trim()
	// 	.superRefine(
	// 		(val, ctx) => {
	// 			if (val.length===0) {
	// 				ctx.addIssue({
	// 					code: "custom",
	// 					origin: "string",
	// 					inclusive: true,
	// 					message: "Latitude is required",
	// 					input: val,
	// 				});
	// 			}
	// 			const [integer_value, decimal_value]=val.split(".");
	// 			if (integer_value&&Number(integer_value)<-90) {
	// 				ctx.addIssue({
	// 					code: "too_small",
	// 					minimum: -90,
	// 					origin: "number",
	// 					inclusive: true,
	// 					message: "Latitude cannot be less than -90 degrees",
	// 					input: val,
	// 				});
	// 			}

	// 			if (decimal_value&&Number(decimal_value)<0&&((Number(integer_value)===-90)&&(Number(decimal_value)>9))) {
	// 				ctx.addIssue({
	// 					code: "too_small",
	// 					minimum: -999999,
	// 					origin: "number",
	// 					inclusive: true,
	// 					message: "Latitude's decimal places cannot be negative",
	// 					input: val,
	// 				});
	// 			}

	// 			if (decimal_value&&Number(decimal_value)>999999) {
	// 				ctx.addIssue({
	// 					code: "too_big",
	// 					maximum: 90,
	// 					origin: "number",
	// 					inclusive: true,
	// 					message: "Latitude's decimal places cannot be more than 999999 degrees",
	// 					input: val,
	// 				});
	// 			}
	// 		},
	// 	),

	// longitude: z
	// 	.string()
	// 	.trim()
	// 	.superRefine(
	// 		(val, ctx) => {
	// 			if (val.length===0) {
	// 				ctx.addIssue({
	// 					code: "custom",
	// 					origin: "string",
	// 					inclusive: true,
	// 					message: "Longitude is required",
	// 					input: val,
	// 				});
	// 			}
	// 			const [integer_value, decimal_value]=val.split(".");
	// 			if (integer_value&&Number(integer_value)<-90) {
	// 				ctx.addIssue({
	// 					code: "too_small",
	// 					minimum: -90,
	// 					origin: "number",
	// 					inclusive: true,
	// 					message: "Longitude cannot be less than -90 degrees",
	// 					input: val,
	// 				});
	// 			}

	// 			if (decimal_value&&Number(decimal_value)<0&&((Number(integer_value)===-90)&&(Number(decimal_value)>9))) {
	// 				ctx.addIssue({
	// 					code: "too_small",
	// 					minimum: -999999,
	// 					origin: "number",
	// 					inclusive: true,
	// 					message: "Longitude's decimal places cannot be negative",
	// 					input: val,
	// 				});
	// 			}

	// 			if (decimal_value&&Number(decimal_value)>999999) {
	// 				ctx.addIssue({
	// 					code: "too_big",
	// 					maximum: 90,
	// 					origin: "number",
	// 					inclusive: true,
	// 					message: "Longitude's decimal places cannot be more than 999999 degrees",
	// 					input: val,
	// 				});
	// 			}
	// 		},
	// 	),
	// elevation_in_feet: z
	// 	.number()
	// 	.max(255, "Please enter a suitable elevation feet").optional(),

	// countryType: z
	// 	.object({
	// 		label: z.string(),
	// 		value: z.string().uppercase(),
	// 		icon: z.string(),
	// 	}).nullable()
	// 	.refine((countryType) => countryType!==null, {
	// 		message: "Please select an Country Type",
	// 	}),
	// providesScheduledServices: z.boolean(),
	// wikipedia_url: z.url({hostname: /^wikipedia\.org$/, error: "URL must have wikipedia in the value"}).nullable(),
	// home_url: z.url().nullable(),
	// images: z
	// 	.array(z.instanceof(File))
	// 	.refine(
	// 		(files) =>
	// 			files.every((file) => ACCEPTED_IMAGE_TYPES.includes(file.type)),
	// 		{
	// 			message: 'Selected files must be JPG or PNG images.'
	// 		}
	// 	)
	// 	.refine(
	// 		(files) => files.every((file) => file.size<=MAX_FILE_SIZE),
	// 		{
	// 			message: `One or more images are too large. Please choose images smaller than ${formatBytes(MAX_FILE_SIZE)}.`
	// 		}
	// 	)
});

type CountrySchemaType=z.output<
	typeof NewCountryAddSchema
>;
const createEmptyCountryForm=(): Partial<CountrySchemaType> => ({
	CountryId: undefined,
	geonameId: undefined,
	iso2: undefined,
	iso3: undefined,
	name: undefined,
	iso_numeric: undefined,
	capital: undefined,
	continent: undefined,
	area_sq_km: undefined,
});

const NewCountryFormData: Ref<Partial<CountrySchemaType>>=ref(
	createEmptyCountryForm(),
);

const handleAddNewCountry=async (
	event: FormSubmitEvent<CountrySchemaType>,
) => {
	console.log("Adding new country...")
	const CountryFormData=new FormData();
	CountryFormData.append(
		"ourcountrys_id",
		String(NewCountryFormData.value.geonameId??undefined)
	);

	// CountryFormData.append(
	// 	"country",
	// 	String(NewCountryFormData.value.country??null)
	// );

	// CountryFormData.append(
	// 	"subdivision",
	// 	String(NewCountryFormData.value.subd??null)
	// );

	// CountryFormData.append(
	// 	"city",
	// 	String(NewCountryFormData.value.city??null)
	// );

	// CountryFormData.append(
	// 	"name",
	// 	String(NewCountryFormData.value.name??null)
	// );

	// CountryFormData.append(
	// 	"ident",
	// 	String(NewCountryFormData.value.ident??null)
	// );

	// CountryFormData.append(
	// 	"iata_code",
	// 	String(NewCountryFormData.value.iata_code??null)
	// );

	// CountryFormData.append(
	// 	"latitude",
	// 	String(NewCountryFormData.value.latitude??null)
	// );

	// CountryFormData.append(
	// 	"longitude",
	// 	String(NewCountryFormData.value.longitude??null)
	// );

	// CountryFormData.append(
	// 	"gps_code",
	// 	String(NewCountryFormData.value.gps_code??null)
	// );
	// CountryFormData.append(
	// 	"country_type",
	// 	String(NewCountryFormData.value.countryType?.value??null)
	// );

	// for (const image of NewCountryFormData.value.images) {
	// 	CountryFormData.append("images", image);
	// }

	modal.open();
	try {
		const response: {id: number, name: string}[]=await useClientSideFetch(
			'/loungeget_admin/countrys/', {method: 'POST', body: CountryFormData}
		)
		console.log(response);
		toast.add({
			title:
				"Country Added Successfully!",
			icon: "material-symbols:check-circle",
			color: "success",
			duration: 5000,
		});
	} catch (error: any) {
		const responseError: FetchError=error;
		console.log()
		const errorData: {ident: [any], ourcountrys_id: [any], latitude: [any], longitude: [any]}=responseError.data;
		for (const error in errorData) {
			console.log(error);
			switch (error) {
				case 'ident':
					CountryFormRef.value?.setErrors([{name: 'ident', message: `${errorData.ident[0]}`}]);
					break;

				case 'ourcountrys_id':
					console.log("our countrys ID field has error")
					CountryFormRef.value?.setErrors([{name: 'ourcountrys_id', message: `${errorData.ourcountrys_id[0]}`}]);
					break;

				case 'latitude':
					console.log("latitude field has error")
					CountryFormRef.value?.setErrors([{name: 'latitude', message: `${errorData.latitude[0]}`}]);
					break;

				case 'longitude':
					console.log("longitude field has error")
					CountryFormRef.value?.setErrors([{name: 'longitude', message: `${errorData.longitude[0]}`}]);
					break;

				default:
					break
			};
		}
		toast.add({
			title: `Error!`,
			description: `${error||"Unknown error"}`,
			color: "error",
			duration: 5000,
		});
	} finally {
		modal.close();
		referenceDataLoadingStatus.value=false
	}

}


const clearAllInputs=() => {
	CountryFormRef.value?.clear();
	NewCountryFormData.value=createEmptyCountryForm();
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};



const handleSubdivisionMenuOpen=(open: boolean) => {
	if (!open) {
		return
	}
}

const deleteCountry=async (countryId: number) => {
	// const overlay = useOverlay()
	// 	.create(ConfirmationModal)
	// 	.open({ id: ObjectID, model: "Country" });

	// const result = await overlay.result;
	// if (result) {
	// 	navigateTo("/admin/countrys/");
	// 	toast.add({
	// 		title: "Country Deleted successfully",
	// 		icon: "material-symbols:check-circle",
	// 		color: "success",
	// 	});
	// }
};


// const handleCountryModalOpen=(open: boolean) => {
// 	if (!open) {
// 		return;
// 	}
// 	fetchReferenceCountriesData();
// 	CountryModalOpenValue.value=true;
// 	referenceDataLoadingStatus.value=true;
// 	try {
// 		const response: {geoname_id: number, name: string}[]=await useClientSideFetch(`/references/countries/`);
// 		countriesList.value=response;
// 		console.log(response);
// 	}
// 	catch (exception) {
// 		console.log(exception);
// 	}
// 	finally {
// 		referenceDataLoadingStatus.value=false;
// 	}
// };

// const {
// 	data: countries,
// 	status,
// 	execute,
// }=await useLazyFetch<
// 	{name: string; code: string; emoji: string}[]
// >("/api/countries.json", {immediate: false});

// function onOpen() {
// 	if (!countries.value?.length) {
// 		execute();
// 	}
// }


const callAPI=async (
): Promise<void> => {
	try {
		const response: {
			country_id: number;
			ourcountrys_id: number;
			next: string|null;
			previous: string|null;
			results: Country[];
		}=await useClientSideFetch(
			"/countrys/paginated-country-list-for-admin/",
		);

		// if (response.total_items===0) {
		// 	countryData.value=undefined;
		// 	totalPages.value=1;

		// 	tableEmptyMessage.value=
		// 		"No countrys match the given query. Please refine your query.";
		// } else {
		// 	countryData.value=response.results;
		// 	totalPages.value=response.total_pages;

		// 	// Clear an old error/empty message.
		// 	tableEmptyMessage.value="";
		// }
	} catch (exception) {
		// const error=exception as FetchError;

		// countryData.value=undefined;

		// tableEmptyMessage.value=
		// 	error.data?.detail??
		// 	"Unable to load countrys.";
	} finally {
		// tableDataLoading.value=false;
	}
};

onMounted(async () => {
	if (!(route.meta.addMode)&&(route.meta.editMode)) {
		console.log("Calling Country API")
		dataLoading.value=true;
		console.log(countryId);
		try {
			const response=await useClientSideFetch(`/references/countries/${countryId}/`);
			console.log(response);
		}
		catch (exception) {
			console.log(exception);
		}
		finally {
			dataLoading.value=false;
		}
	}
})
</script>

<style scoped></style>
