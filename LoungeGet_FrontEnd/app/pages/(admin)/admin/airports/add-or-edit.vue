<template>
	<section id="airport_add_or_edit" v-if="dataLoading">
		<SkeletonsIndividualEntityLoading />
	</section>
	<section id="airport_add_or_edit" v-else>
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
								? "Airport Name here"
								:"Add Airport"
						}}
					</h1>

					<UButton color="error" size="xl" label="Delete" type="button"
						leadingIcon="material-symbols:delete-forever-outline" :ui="{
							base: 'justify-center lg:justify-start cursor-pointer ',
						}" @click="deleteAirport(airportId)" v-if="route.meta.editMode" />
				</div>
			</template>

			<template #default>
				<UForm :schema="AirportSchema" :state="NewAirportFormData" @submit="handleAddNewAirport" ref="AirportFormRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField label="Airport ID" name="AirportId" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewAirportFormData.AirportId"
							placeholder="This field will be automatically populated. No value is needed to enter" color="info"
							size="xl" disabled class="w-full" />
					</UFormField>
					<UFormField label="OurAirports ID" name="OurAirportsId" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="NewAirportFormData.OurAirportsId" placeholder="Enter OurAirports ID" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewAirportFormData.OurAirportsId" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewAirportFormData.OurAirportsId=undefined}" />
							</template>
						</UInput>
					</UFormField>
					<UFormField label="Identifier" name="ident" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="NewAirportFormData.ident" placeholder="Enter Identifier" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewAirportFormData.ident" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewAirportFormData.ident=undefined}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField label="Airport Name" name="name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="NewAirportFormData.name" placeholder="Enter airport name" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="NewAirportFormData.name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {NewAirportFormData.name=undefined}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField label="IATA Code (optional)" name="iata_code" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewAirportFormData.iata_code" placeholder="Enter IATA code (e.g. LHR)" color="info"
							@click="() => {NewAirportFormData.iata_code=undefined}" size="xl" class="w-full uppercase" />
					</UFormField>

					<UFormField label="Country" name="country" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="NewAirportFormData.country" size="xl" color="info" :items="countriesList" clear
							label-key="name" clear-icon="material-symbols:delete-forever-outline"
							:loading="referenceDataLoadingStatus" icon="material-symbols:globe" loading-icon="material-symbols:globe"
							:search-input="{icon: 'i-lucide-search'}" placeholder="Select country" class="w-full" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" @change="fetchReferenceSubdivisionsAsWellAsReferenceLessCitiesForCountry(NewAirportFormData.country)"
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

						<USelectMenu v-model="NewAirportFormData.subd" size="xl" color="info" :items="subdivisionsList" clear
							:disabled="NewAirportFormData.country===null" clear-icon="material-symbols:delete-forever-outline"
							label-key="name" value-key="geoname_id" :loading="referenceDataLoadingStatus"
							icon="material-symbols:globe" loading-icon="material-symbols:globe"
							:search-input="{icon: 'i-lucide-search'}" placeholder="Select subdivision" class="w-full" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" @update:open="handleSubdivisionMenuOpen"
							@change="fetchReferenceCitiesForSubdivision(NewAirportFormData.subd)" @clear="removeSelectedSubdivision">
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
						<USelectMenu v-model="NewAirportFormData.city" size="xl" color="info" :items="citiesList" label-key="name"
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
						<UInput v-model="NewAirportFormData.latitude" placeholder="Enter latitude co-ordinates" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="Longitude" name="longitude" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewAirportFormData.longitude" placeholder="Enter longitude co-ordinates" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="GPS Code (optional)" name="gps_code" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewAirportFormData.gps_code" placeholder="Enter GPS Code" color="info" size="xl"
							class="w-full" />
					</UFormField>

					<UFormField label="Elevation (in feet)" name="elevation_in_feet" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="NewAirportFormData.elevation_in_feet" placeholder="Enter Elevation (in feet)" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="Airport Type" name="airportType" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="NewAirportFormData.airportType" size="xl" color="info" :items="AirportTypesList" clear
							clear-icon="material-symbols:delete-forever-outline" :icon="NewAirportFormData.airportType?.icon"
							:search-input="{icon: 'i-lucide-search'}" placeholder="Select airport type" class="w-full" :ui="{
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
						}" v-model="NewAirportFormData.providesScheduledServices" :items="providesScheduledServicesOptions" color="info"
							orientation="horizontal" variant="list" size="xl" />
					</UFormField>


					<UFormField label="Wikipedia URL (optional)" name="wikipedia_url" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewAirportFormData.wikipedia_url" placeholder="Enter Wikipedia URL" color="info"
							size="xl" class="w-full" />
					</UFormField>
					<UFormField label="HomePage URL (optional)" name="home_url" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.nullable="NewAirportFormData.home_url" placeholder="Enter Home Page URL" color="info"
							size="xl" class="w-full" />
					</UFormField>

					<UFormField label="Airport Images" name="images" :ui="{
						root: 'col-span-12 lg:col-span-2',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UFileUpload multiple color="info" highlight size="xl" label="Add Images Here"
							description="JPG or PNG files only; max 10MB" dropzone interactive v-model="NewAirportFormData.images"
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
import type {Airport} from "~/types/airport";
import type {FormErrorEvent, FormError, SelectItem, SelectMenuItem, FormSubmitEvent} from '@nuxt/ui'
import {FetchError} from "ofetch";
import {ModalsConfirmationModal, ModalsPendingModal} from "#components";
import {error} from "#build/ui";

const modal=useOverlay().create(ModalsPendingModal);

const route=useRoute();
const airportId=Number(route.params.id);

if (route.meta.editMode) {
	useSeoMeta({
		title: () => `Editing (Insert Airport name here)`,
	});
}
else {
	useSeoMeta({title: "Add New Airport"});
}

definePageMeta({
	layout: "admin-facing",
});
const toast=useToast();
const AirportFormRef=useTemplateRef('AirportFormRef');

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
const AirportTypesList: Ref<SelectMenuItem[]>=ref([
	{
		label: 'Large Airport',
		value: 'LARGE',
		icon: 'fa7-solid:plane',
	},
	{
		label: 'Medium Airport',
		value: 'MEDIUM',
		icon: 'fa7-solid:plane-departure',
	},
	{
		label: 'Small Airport',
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

const AirportSchema=z.object({
	AirportId: z.coerce.number().optional(),
	OurAirportsId: z.coerce.number("ID must be a number"),
	ident: z.string("Identifier is required").trim().uppercase("Identifier must always be in uppercase").max(12, ("Identifier cannot exceed 12 characters")),
	name: z
		.string("Airport Name is required")
		.trim()
		.min(2, "Airport Name must be at least 2 characters"),

	iata_code: z
		.string()
		.trim()
		.length(3, "IATA code must be exactly 3 characters")
		.regex(/^[A-Za-z]{3}$/, "IATA code must contain only letters")
		.transform((value) => value.toUpperCase()).optional(),

	country: z
		.object({
			name: z.string(),
			geoname_id: z.coerce.number().positive(),
		}, {error: "Please select a country"}),


	subd: z
		.object({
			name: z.string(),
			geoname_id: z.coerce.number().positive(),
		})
		.optional(),

	city: z
		.object({
			label: z.string(),
			value: z.coerce.number().positive(),
		})
		.nullish(),
	gps_code: z.coerce.string().uppercase().max(8, "GPS Code cannot exceed 8 characters").optional(),

	latitude: z.coerce
		.number()
		.min(-90)
		.max(90)
		.refine(
			(latitude) => Number.isInteger(latitude*1000000),
			{
				message: "Maximum 6 decimal places allowed",
			}
		).optional(),

	longitude: z.coerce
		.number()
		.min(-180)
		.max(180)
		.refine(
			(longitude) => Number.isInteger(longitude*1000000),
			{
				message: "Maximum 6 decimal places allowed",
			}
		).optional(),
	elevation_in_feet: z.coerce
		.number("Please enter a valid elevation feet value")
		.max(255, "Please enter a suitable elevation feet").optional(),

	airportType: z
		.object({
			label: z.string(),
			value: z.string().uppercase(),
			icon: z.string(),
		}, {error: "Please select an Airport Type"}).nullable(),
		
	providesScheduledServices: z.boolean(),
	wikipedia_url: z.url({hostname: /^wikipedia\.org$/, error: "URL must have wikipedia in the value"}).nullable(),
	home_url: z.url("Please enter a valid URL").nullable(),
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

type AirportSchemaType=z.output<typeof AirportSchema>;

const createEmptyAirportForm=(): Partial<AirportSchemaType> => ({
	AirportId: undefined,
	OurAirportsId: undefined,
	ident: undefined,
	name: undefined,
	iata_code: undefined,
	country: undefined,
	subd: undefined,
	city: undefined,
	latitude: undefined,
	longitude: undefined,
	gps_code: undefined,
	elevation_in_feet: undefined,
	airportType: undefined,
	providesScheduledServices: false,
	wikipedia_url: undefined,
	home_url: undefined,
	images: [],
});

const NewAirportFormData: Ref<Partial<AirportSchemaType>>=ref(
	createEmptyAirportForm(),
);

const handleAddNewAirport=async (
	event: FormSubmitEvent<AirportSchemaType>,
) => {
	const AirportFormData=new FormData();
	AirportFormData.append(
		"ourairports_id",
		String(NewAirportFormData.value.OurAirportsId??undefined)
	);

	AirportFormData.append(
		"country",
		String(NewAirportFormData.value.country??null)
	);

	AirportFormData.append(
		"subdivision",
		String(NewAirportFormData.value.subd??null)
	);

	AirportFormData.append(
		"city",
		String(NewAirportFormData.value.city??null)
	);

	AirportFormData.append(
		"name",
		String(NewAirportFormData.value.name??null)
	);

	AirportFormData.append(
		"ident",
		String(NewAirportFormData.value.ident??null)
	);

	AirportFormData.append(
		"iata_code",
		String(NewAirportFormData.value.iata_code??null)
	);

	AirportFormData.append(
		"latitude",
		String(NewAirportFormData.value.latitude??null)
	);

	AirportFormData.append(
		"longitude",
		String(NewAirportFormData.value.longitude??null)
	);

	AirportFormData.append(
		"gps_code",
		String(NewAirportFormData.value.gps_code??null)
	);
	AirportFormData.append(
		"airport_type",
		String(NewAirportFormData.value.airportType?.value??null)
	);

	if (NewAirportFormData.value.images?.length!==0) {
		for (const image of NewAirportFormData.value.images!) {
			AirportFormData.append("images", image);
		}
	}

	modal.open();
	try {
		const response: {id: number, name: string}[]=await useClientSideFetch(
			'/loungeget_admin/airports/', {method: 'POST', body: AirportFormData}
		)
		toast.add({
			title:
				"Airport Added Successfully!",
			icon: "material-symbols:check-circle",
			color: "success",
			duration: 5000,
		});
	} catch (error: any) {
		const responseError: FetchError=error;
		console.log()
		const errorData: {ident: [any], ourairports_id: [any], latitude: [any], longitude: [any]}=responseError.data;
		for (const error in errorData) {
			console.log(error);
			switch (error) {
				case 'ident':
					AirportFormRef.value?.setErrors([{name: 'ident', message: `${errorData.ident[0]}`}]);
					break;

				case 'ourairports_id':
					console.log("our airports ID field has error")
					AirportFormRef.value?.setErrors([{name: 'ourairports_id', message: `${errorData.ourairports_id[0]}`}]);
					break;

				case 'latitude':
					console.log("latitude field has error")
					AirportFormRef.value?.setErrors([{name: 'latitude', message: `${errorData.latitude[0]}`}]);
					break;

				case 'longitude':
					console.log("longitude field has error")
					AirportFormRef.value?.setErrors([{name: 'longitude', message: `${errorData.longitude[0]}`}]);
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
	AirportFormRef.value?.clear();
	NewAirportFormData.value=createEmptyAirportForm();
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
				'/references/countrieslist/',
			)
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

const fetchReferenceSubdivisionsAsWellAsReferenceLessCitiesForCountry=async (country: {geoname_id: number, name: string}|undefined) => {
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


const fetchReferenceCitiesForSubdivision=async (subdivision: {geoname_id: number, name: string}|undefined) => {
	referenceDataLoadingStatus.value=true
	try {

		if (subdivision) {
			citiesList.value=[];
			NewAirportFormData.value.city=null;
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
		NewAirportFormData.value.subd=undefined;
	}
	if (citiesList.value.length!==0) {
		citiesList.value=[];
		NewAirportFormData.value.city=null;
		citiesWithoutSubdivisionsList.value=[];
	}
}

const removeSelectedSubdivision=() => {
	if (citiesList.value.length!==0) {
		citiesList.value=[];
		NewAirportFormData.value.city=null;
		citiesList.value=citiesWithoutSubdivisionsList.value;
	}
}
const deleteAirport=async (airportId: number) => {
	// const overlay = useOverlay()
	// 	.create(ModalsConfirmationModal)
	// 	.open({ id: ObjectID, model: "Airport" });

	// const result = await overlay.result;
	// if (result) {
	// 	navigateTo("/admin/airports/");
	// 	toast.add({
	// 		title: "Airport Deleted successfully",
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
			airport_id: number;
			ourairports_id: number;
			next: string|null;
			previous: string|null;
			results: Airport[];
		}=await useClientSideFetch(
			"/airports/paginated-airport-list-for-admin/",
		);

		// if (response.total_items===0) {
		// 	airportData.value=undefined;
		// 	totalPages.value=1;

		// 	tableEmptyMessage.value=
		// 		"No airports match the given query. Please refine your query.";
		// } else {
		// 	airportData.value=response.results;
		// 	totalPages.value=response.total_pages;

		// 	// Clear an old error/empty message.
		// 	tableEmptyMessage.value="";
		// }
	} catch (exception) {
		// const error=exception as FetchError;

		// airportData.value=undefined;

		// tableEmptyMessage.value=
		// 	error.data?.detail??
		// 	"Unable to load airports.";
	} finally {
		// tableDataLoading.value=false;
	}
};

onMounted(async () => {
	if (!(route.meta.addMode)&&(route.meta.editMode)) {
		dataLoading.value=true;
		try {
			const response=await useClientSideFetch(`/loungeget_admin/airports/${airportId}`);
		}
		catch (exception) {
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
