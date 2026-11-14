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
					<UFormField label="OurCountrys ID" name="OurCountrysId" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="NewCountryFormData.OurCountrysId" placeholder="Enter OurCountrys ID" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.OurCountrysId" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.OurCountrysId=undefined}" />
							</template>
						</UInput>
					</UFormField>
					<UFormField label="Identifier" name="ident" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="NewCountryFormData.ident" placeholder="Enter Identifier" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.ident" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.ident=''}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField label="Country Name" name="name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="NewCountryFormData.name" placeholder="Enter country name" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewCountryFormData.name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewCountryFormData.name=null}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField label="IATA Code (optional)" name="iata_code" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewCountryFormData.iata_code" placeholder="Enter IATA code (e.g. LHR)" color="info"
							@click="() => {NewCountryFormData.iata_code=null}" size="xl" class="w-full uppercase" />
					</UFormField>

					<UFormField label="Country" name="country" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="NewCountryFormData.country" size="xl" color="info" :items="countriesList" clear
							label-key="name" clear-icon="material-symbols:delete-forever-outline"
							:loading="referenceDataLoadingStatus" icon="material-symbols:globe" loading-icon="material-symbols:globe"
							:search-input="{icon: 'i-lucide-search'}" placeholder="Select country" class="w-full" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" @change="fetchReferenceSubdivisionsAsWellAsReferenceLessCitiesForCountry(NewCountryFormData.country)"
							@clear="removeSelectedCountry">
							<template #empty>
								<p v-if="referenceDataLoadingStatus">Please wait! fetching data...</p>
								<p v-else>Error! Please try again</p>
							</template>
						</USelectMenu>
					</UFormField>

					<UFormField label="Subdivision" name="subd" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">

						<USelectMenu v-model="NewCountryFormData.subd" size="xl" color="info" :items="subdivisionsList" clear
							:disabled="NewCountryFormData.country===null" clear-icon="material-symbols:delete-forever-outline"
							label-key="name" :loading="referenceDataLoadingStatus" icon="material-symbols:globe"
							loading-icon="material-symbols:globe" :search-input="{icon: 'i-lucide-search'}"
							placeholder="Select subdivision" class="w-full" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" @update:open="handleSubdivisionMenuOpen"
							@change="fetchReferenceCitiesForSubdivision(NewCountryFormData.subd)" @clear="removeSelectedSubdivision">
							<template #empty>
								<p v-if="referenceDataLoadingStatus">Please wait! fetching data...</p>
								<p v-else-if="!referenceDataLoadingStatus&&subdivisionsList.length==0">Sorry! No subdivisions exist
									for this country</p>
								<p v-else>Error! Please try again</p>
							</template>
						</USelectMenu>
					</UFormField>

					<UFormField label="City" name="city" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="NewCountryFormData.city" size="xl" color="info" :items="citiesList" label-key="name"
							clear :disabled="citiesList.length===0&&citiesWithoutSubdivisionsList.length===0"
							clear-icon="material-symbols:delete-forever-outline" :loading="referenceDataLoadingStatus"
							icon="material-symbols:globe" loading-icon="material-symbols:globe"
							:search-input="{icon: 'i-lucide-search'}" placeholder="Select city" class="w-full" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}">
							<template #empty>
								<p v-if="referenceDataLoadingStatus">Please wait! fetching data...</p>
								<p v-else-if="!referenceDataLoadingStatus&&citiesList.length==0">Sorry! No cities exist
									for this subdivsion</p>
								<p v-else>Error! Please try again</p>
							</template>
						</USelectMenu>
					</UFormField>

					<UFormField label="Latitude" name="latitude" :ui="{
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
						<UInput v-model.nullable="NewCountryFormData.wikipedia_url" placeholder="Enter Wikipedia URL" color="info" size="xl"
							class="w-full" />
					</UFormField>
					<UFormField label="HomePage URL (optional)" name="home_url" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewCountryFormData.home_url" placeholder="Enter Home Page URL" color="info" size="xl"
							class="w-full" />
					</UFormField>

					<UFormField label="Country Images" name="images" :ui="{
						root: 'col-span-12 lg:col-span-2',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UFileUpload multiple color="info" highlight size="xl" label="Add Images Here"
							description="JPG or PNG files only; max 10MB" dropzone interactive v-model="NewCountryFormData.images"
							accept="image/jpeg,image/png" />
					</UFormField>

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

const MAX_FILE_SIZE=10*1024*1024; // 10MB
const ACCEPTED_IMAGE_TYPES=[
	"image/jpeg",
	"image/jpg",
	"image/png",
];
const formatBytes=(bytes: number, decimals=2) => {
	if (bytes===0) return '0 Bytes'
	const k=1024
	const dm=decimals<0? 0:decimals
	const sizes=['Bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB']
	const i=Math.floor(Math.log(bytes)/Math.log(k))
	return Number.parseFloat((bytes/Math.pow(k, i)).toFixed(dm))+' '+sizes[i]
}
const dataLoading: Ref<boolean>=ref(false);
const countriesList: Ref<SelectMenuItem[]>=ref([]);
const subdivisionsList: Ref<SelectMenuItem[]>=ref([]);
const citiesList: Ref<SelectMenuItem[]>=ref([]);
const citiesWithoutSubdivisionsList: Ref<SelectMenuItem[]>=ref([]);
const referenceDataLoadingStatus: Ref<boolean>=ref(false);
const CountryTypesList: Ref<SelectMenuItem[]>=ref([
	{
		label: 'Large Country',
		value: 'LARGE',
		icon: 'fa7-solid:plane',
	},
	{
		label: 'Medium Country',
		value: 'MEDIUM',
		icon: 'fa7-solid:plane-departure',
	},
	{
		label: 'Small Country',
		value: 'SMALL',
		icon: 'fa7-solid:plane-arrival',
	},
	{
		label: 'Heliport',
		value: 'HELIPORT',
		icon: 'fa7-solid:helicopter',
	},
	{
		label: 'Seaplane Base',
		value: 'SEAPLANE',
		icon: 'fa7-solid:helicopter',
	},
	{
		label: 'Balloon Port',
		value: 'BALLOON',
		icon: 'mdi:airballoon-outline',
	},
	{
		label: 'Closed',
		value: 'CLOSED',
		icon: 'mdi:airplane-alert',
	},
]);
const providesScheduledServicesOptions: Ref<SelectItem[]>=ref([
	{
		label: 'No',
		value: false,
	},
	{
		label: 'Yes',
		value: true,
	}
])

const NewCountryAddSchema=z.object({
	CountryId: z.number().nullable(),
	OurCountrysId: z.number("ID must be a number").default(-1),
	ident: z.string().trim().uppercase("Identifier must always be in uppercase").max(12, ("Identifier cannot exceed 12 characters")),
	name: z
		.string()
		.trim()
		.min(2, "Country Name must be at least 2 characters").nullable(),

	iata_code: z
		.string()
		.trim()
		.length(3, "IATA code must be exactly 3 characters")
		.regex(/^[A-Za-z]{3}$/, "IATA code must contain only letters")
		.transform((value) => value.toUpperCase())
		.nullable(),

	country: z
		.object({
			name: z.string().nullable(),
			geoname_id: z.number().positive(),
		})
		.nullable()
		.refine((country) => country!==null, {
			message: "Please select a country",
		}),

	subd: z
		.object({
			name: z.string(),
			geoname_id: z.number().positive(),
		})
		.nullable(),

	city: z
		.object({
			label: z.string(),
			value: z.number().positive(),
		})
		.nullable(),
	gps_code: z.string().uppercase().max(4, "GPS Code cannot exceed 4 characters").nullable(),

	latitude: z
		.string()
		.trim()
		.superRefine(
			(val, ctx) => {
				if (val.length===0) {
					ctx.addIssue({
						code: "custom",
						origin: "string",
						inclusive: true,
						message: "Latitude is required",
						input: val,
					});
				}
				const [integer_value, decimal_value]=val.split(".");
				if (integer_value&&Number(integer_value)<-90) {
					ctx.addIssue({
						code: "too_small",
						minimum: -90,
						origin: "number",
						inclusive: true,
						message: "Latitude cannot be less than -90 degrees",
						input: val,
					});
				}

				if (decimal_value&&Number(decimal_value)<0&&((Number(integer_value)===-90)&&(Number(decimal_value)>9))) {
					ctx.addIssue({
						code: "too_small",
						minimum: -999999,
						origin: "number",
						inclusive: true,
						message: "Latitude's decimal places cannot be negative",
						input: val,
					});
				}

				if (decimal_value&&Number(decimal_value)>999999) {
					ctx.addIssue({
						code: "too_big",
						maximum: 90,
						origin: "number",
						inclusive: true,
						message: "Latitude's decimal places cannot be more than 999999 degrees",
						input: val,
					});
				}
			},
		),

	longitude: z
		.string()
		.trim()
		.superRefine(
			(val, ctx) => {
				if (val.length===0) {
					ctx.addIssue({
						code: "custom",
						origin: "string",
						inclusive: true,
						message: "Longitude is required",
						input: val,
					});
				}
				const [integer_value, decimal_value]=val.split(".");
				if (integer_value&&Number(integer_value)<-90) {
					ctx.addIssue({
						code: "too_small",
						minimum: -90,
						origin: "number",
						inclusive: true,
						message: "Longitude cannot be less than -90 degrees",
						input: val,
					});
				}

				if (decimal_value&&Number(decimal_value)<0&&((Number(integer_value)===-90)&&(Number(decimal_value)>9))) {
					ctx.addIssue({
						code: "too_small",
						minimum: -999999,
						origin: "number",
						inclusive: true,
						message: "Longitude's decimal places cannot be negative",
						input: val,
					});
				}

				if (decimal_value&&Number(decimal_value)>999999) {
					ctx.addIssue({
						code: "too_big",
						maximum: 90,
						origin: "number",
						inclusive: true,
						message: "Longitude's decimal places cannot be more than 999999 degrees",
						input: val,
					});
				}
			},
		),
	elevation_in_feet: z
		.number()
		.max(255, "Please enter a suitable elevation feet").nullable(),

	countryType: z
		.object({
			label: z.string(),
			value: z.string().uppercase(),
			icon: z.string(),
		}).nullable()
		.refine((countryType) => countryType!==null, {
			message: "Please select an Country Type",
		}),
	providesScheduledServices: z.boolean(),
	wikipedia_url: z.url({hostname: /^wikipedia\.org$/, error: "URL must have wikipedia in the value"}).nullable(),
	home_url: z.url().nullable(),
	images: z
		.array(z.instanceof(File))
		.refine(
			(files) =>
				files.every((file) => ACCEPTED_IMAGE_TYPES.includes(file.type)),
			{
				message: 'Selected files must be JPG or PNG images.'
			}
		)
		.refine(
			(files) => files.every((file) => file.size<=MAX_FILE_SIZE),
			{
				message: `One or more images are too large. Please choose images smaller than ${formatBytes(MAX_FILE_SIZE)}.`
			}
		)
});

type NewCountryFormInput=z.input<
	typeof NewCountryAddSchema
>;
type NewCountryFormOutput=z.output<
	typeof NewCountryAddSchema
>;
const createEmptyCountryForm=(): NewCountryFormInput => ({
	CountryId: null,
	OurCountrysId: undefined,
	ident: '',
	name: null,
	iata_code: null,
	country: null,
	subd: null,
	city: null,
	latitude: "",
	longitude: "",
	gps_code: null,
	elevation_in_feet: null,
	countryType: null,
	providesScheduledServices: false,
	wikipedia_url: null,
	home_url: null,
	images: [],
});

const NewCountryFormData: Ref<NewCountryFormInput>=ref(
	createEmptyCountryForm(),
);

const handleAddNewCountry=async (
	event: FormSubmitEvent<NewCountryFormOutput>,
) => {
	console.log("Adding new country...")
	const CountryFormData=new FormData();
	CountryFormData.append(
		"ourcountrys_id",
		String(NewCountryFormData.value.OurCountrysId??"")
	);

	CountryFormData.append(
		"country",
		String(NewCountryFormData.value.country??null)
	);

	CountryFormData.append(
		"subdivision",
		String(NewCountryFormData.value.subd??null)
	);

	CountryFormData.append(
		"city",
		String(NewCountryFormData.value.city??null)
	);

	CountryFormData.append(
		"name",
		String(NewCountryFormData.value.name??null)
	);

	CountryFormData.append(
		"ident",
		String(NewCountryFormData.value.ident??null)
	);

	CountryFormData.append(
		"iata_code",
		String(NewCountryFormData.value.iata_code??null)
	);

	CountryFormData.append(
		"latitude",
		String(NewCountryFormData.value.latitude??null)
	);

	CountryFormData.append(
		"longitude",
		String(NewCountryFormData.value.longitude??null)
	);

	CountryFormData.append(
		"gps_code",
		String(NewCountryFormData.value.gps_code??null)
	);
	CountryFormData.append(
		"country_type",
		String(NewCountryFormData.value.countryType?.value??null)
	);

	for (const image of NewCountryFormData.value.images) {
		CountryFormData.append("images", image);
	}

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
		countriesList.value=[];
	} finally {
		modal.close();
		referenceDataLoadingStatus.value=false
	}

}


const clearAllInputs=() => {
	CountryFormRef.value?.clear();
	NewCountryFormData.value=createEmptyCountryForm();
	subdivisionsList.value=[];
	citiesList.value=[];
	toast.add({
		title: "All Fields cleared successfully",
		icon: "material-symbols:check-circle",
		color: "neutral",
	});
};


const fetchReferenceCountries=async () => {
	referenceDataLoadingStatus.value=true
	try {
		if (countriesList.value.length===0) {
			const response: {geoname_id: number, name: string}[]=await useClientSideFetch(
				'/references/countries/',
			)
			console.log(response);
			countriesList.value=response;
		}
	} catch (error) {
		countriesList.value=[];
	} finally {
		referenceDataLoadingStatus.value=false
	}
}


const handleSubdivisionMenuOpen=(open: boolean) => {
	if (!open) {
		return
	}
}

const fetchReferenceSubdivisionsAsWellAsReferenceLessCitiesForCountry=async (country: {geoname_id: number, name: string|null}|null) => {
	referenceDataLoadingStatus.value=true
	try {
		if (country) {
			const response: {subdivisions: {geoname_id: number, name: string}[], cities_without_subdivisions: {geoname_id: number, name: string}[]}=await useClientSideFetch(
				`/references/combinedsubdivisionsandcitiesforcountry/${country.geoname_id}`,
			)
			subdivisionsList.value=response.subdivisions;
			citiesWithoutSubdivisionsList.value=response.cities_without_subdivisions;
			citiesList.value=citiesWithoutSubdivisionsList.value;
		}
	} catch (error) {
		subdivisionsList.value=[];
	}
	finally {
		referenceDataLoadingStatus.value=false
	}
}


const fetchReferenceCitiesForSubdivision=async (subdivision: {geoname_id: number, name: string|null}|null) => {
	referenceDataLoadingStatus.value=true
	try {

		if (subdivision) {
			citiesList.value=[];
			NewCountryFormData.value.city=null;
			const response: {geoname_id: number, name: string}[]=await useClientSideFetch(
				`/references/cities/${subdivision.geoname_id}`,
			)
			citiesList.value=response;
		}
	} catch (error) {
		citiesList.value=[];
	}
	finally {
		referenceDataLoadingStatus.value=false
	}
}

const removeSelectedCountry=() => {
	if (subdivisionsList.value.length!==0) {
		subdivisionsList.value=[];
		NewCountryFormData.value.subd=null;
	}
	if (citiesList.value.length!==0) {
		citiesList.value=[];
		NewCountryFormData.value.city=null;
		citiesWithoutSubdivisionsList.value=[];
	}
}

const removeSelectedSubdivision=() => {
	if (citiesList.value.length!==0) {
		citiesList.value=[];
		NewCountryFormData.value.city=null;
		citiesList.value=citiesWithoutSubdivisionsList.value;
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
		dataLoading.value=true;
		console.log("Edit Existing Country");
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
	else {
		fetchReferenceCountries();
	}
})
</script>

<style scoped></style>
