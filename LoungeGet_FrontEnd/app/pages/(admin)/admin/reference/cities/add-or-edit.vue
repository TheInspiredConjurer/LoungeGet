<template>
	<section id="city_add_or_edit" v-if="dataLoading">
		<SkeletonsIndividualEntityLoading />
	</section>
	<section id="city_add_or_edit" v-else>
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
								? CityFormData.name
								:"Add City"
						}}
					</h1>

					<UButton color="error" size="xl" label="Delete" type="button"
						leadingIcon="material-symbols:delete-forever-outline" :ui="{
							base: 'justify-center lg:justify-start cursor-pointer ',
						}" @click="deleteCity(cityId)" v-if="route.meta.editMode" />
				</div>
			</template>

			<template #default>
				<UForm :schema="NewCityAddSchema" :state="CityFormData" @error="findErrors"
					@submit="handleAddNewCityOrUpdateExistingCity" ref="CityFormRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField label="City ID" name="id" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="CityFormData.city_id"
							placeholder="This field will be automatically populated. No value is needed to enter" color="info"
							size="xl" disabled class="w-full" />
					</UFormField>
					<UFormField label="Geoname ID" name="geoname_id" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="CityFormData.geoname_id" placeholder="Enter Geoname ID" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CityFormData.geoname_id" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CityFormData.geoname_id=undefined; CityFormRef?.clear('geoname_id')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="City Name" name="name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="CityFormData.name" placeholder="Enter city name" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CityFormData.name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CityFormData.name=undefined; CityFormRef?.clear('name')}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField label="ASCII Name" name="ascii_name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="CityFormData.ascii_name" placeholder="Enter subdivision ASCII name"
							color="info" size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CityFormData.ascii_name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CityFormData.ascii_name=undefined; CityFormRef?.clear('ascii_name')}" />
							</template>
						</UInput>
					</UFormField>

					<UFormField label="Feature Code" name="feature_code" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="CityFormData.feature_code" placeholder="Enter feature code" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CityFormData.feature_code" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CityFormData.feature_code=undefined; CityFormRef?.clear('feature_code')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Latitude" name="latitude" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="CityFormData.latitude" placeholder="Enter latitude co-ordinates" color="info"
							size="xl" class="w-full" />
						<template v-if="CityFormData.latitude" #trailing>
							<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
								@click="() => {CityFormData.latitude=undefined; CityFormRef?.clear('latitude')}" />
						</template>
					</UFormField>

					<UFormField label="Longitude" name="longitude" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="CityFormData.longitude" placeholder="Enter longitude co-ordinates" color="info"
							size="xl" class="w-full" />
					</UFormField>


					<UFormField label="Population" name="population" hint="Do not use comma separators" :ui="{
						root: 'col-span-12 lg:col-span-1',
					}">
						<UInput v-model.number="CityFormData.population" placeholder="Enter Population size" size="xl" color="info"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CityFormData.population" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CityFormData.population=undefined; CityFormRef?.clear('population')}" />
							</template>
						</UInput>
					</UFormField>



					<UFormField label="Time Zone" name="timezone" :ui="{
						root: 'col-span-12 lg:col-span-1',
					}">
						<UInput v-model.number="CityFormData.timezone"
							placeholder="Enter Time Zone (e.g. Asia/Kolkata, Europe/Kyiv)" size="xl" color="info" class="w-full"
							:ui="{trailing: 'pe-1'}">
							<template v-if="CityFormData.timezone" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CityFormData.timezone=undefined; CityFormRef?.clear('timezone')}" />
							</template>
						</UInput>
					</UFormField>



					<UFormField label="Country" name="country" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="CityFormData.country" size="xl" color="info" :items="countryList"
							value-key="country_id" label-key="name" clear clear-icon="material-symbols:delete-forever-outline"
							icon="material-symbols:globe-uk-sharp" :search-input="{icon: 'i-lucide-search'}"
							placeholder="Select parent country" class="w-full"
							@clear="() => {CityFormData.country=undefined; CityFormRef?.clear('country')}" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" />
					</UFormField>


					<UFormField label="Subdivision" name="subdivision" hint="Optional" :ui="{
						root: 'col-span-12 lg:col-span-1',
					}">
						<USelectMenu v-model="CityFormData.subdivision" size="xl" color="info" :items="subdivisionList"
							value-key="subdivision_id" label-key="name" clear clear-icon="material-symbols:delete-forever-outline"
							icon="material-symbols:globe-uk-sharp" :search-input="{icon: 'i-lucide-search'}"
							placeholder="Select subdivision (if applicable)" class="w-full"
							@clear="() => {CityFormData.subdivision=undefined; CityFormRef?.clear('subdivision')}" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" />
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
import type {CityResponse} from "~/types/reference";
import type {SelectMenuItem, FormSubmitEvent} from '@nuxt/ui'
import {FetchError} from "ofetch";
import {ModalsConfirmationModal, ModalsPendingModal} from "#components";

const pendingModal=useOverlay().create(ModalsPendingModal);
const confirmationModal=useOverlay().create(ModalsConfirmationModal);

const route=useRoute();
const cityId=Number(route.params.cityId);

const findErrors=(error: any) => {
	console.log("Hi");
	console.log(CityFormData.value.country);
	console.log(error)
	console.log(CityFormRef.value?.errors);
}
definePageMeta({
	layout: "admin-facing",
});
const toast=useToast();
const CityFormRef=useTemplateRef('CityFormRef');
const dataLoading: Ref<boolean>=ref(false);
const countryList: Ref<SelectMenuItem[]|undefined>=ref(undefined);
const subdivisionList: Ref<SelectMenuItem[]|undefined>=ref(undefined);

const NewCityAddSchema=z.object({
	city_id: z.number().optional(),
	geoname_id: z.number("Geoname ID is required and must be a number").int("Geoname ID must be a natural number").positive("Geoname ID cannot be negative"),
	name: z
		.string("City name is required")
		.trim()
		.min(2, "City name must be at least 2 characters"),

	code: z
		.string("Code is required")
		.trim()
		.max(10, "Code cannot be greater than 10 characters"),

	ascii_name: z
		.string("ASCII Name is required")
		.trim()
		.min(2, "ASCII Name must be at least 2 characters"),

	latitude: z
		.number("Latitude must be a number")
		.min(-90)
		.max(90)
		.refine(
			(latitude) => Number.isInteger(latitude*1000000),
			{
				message: "Maximum 6 decimal places allowed",
			}
		).default(0),

	longitude: z
		.number("Longitude must be a number")
		.min(-180)
		.max(180)
		.refine(
			(longitude) => Number.isInteger(longitude*1000000),
			{
				message: "Maximum 6 decimal places allowed",
			}
		).default(0),

	population: z
		.number("Population must be a number")
		.min(0, "Population cannot be negative or 0")
		.max(9999999999999, "Population count cannot exceed 9999999999999.99").optional(),


	timezone: z
		.string("Time Zone is required")
		.trim()
		.min(2, "Time Zone must be at least 2 characters"),


	feature_code: z
		.string("Feature Code is required")
		.trim()
		.min(2, "City name must be at least 2 characters"),

	country: z.number("Country is required"),
	subdivision: z.number("Country must be a number").optional(),
});


type CityFormInputType=z.input<typeof NewCityAddSchema>;
type CityFormOutputType=z.output<typeof NewCityAddSchema>;

const createEmptyCityForm=(): Partial<CityFormInputType> => ({
	city_id: undefined,
	geoname_id: undefined,
	ascii_name: undefined,
	name: undefined,
	latitude: undefined,
	longitude: undefined,
	population: undefined,
	timezone: undefined,
	feature_code: undefined,
	country: undefined,
	subdivision: undefined,
});


const CityFormData: Ref<Partial<CityFormInputType>>=ref(
	createEmptyCityForm(),
);

useHead({
	title: () => route.meta.editMode? `Editing ${CityFormData.value.name}`:"Add New City",
})


const handleAddNewCityOrUpdateExistingCity=async (
	event: FormSubmitEvent<CityFormOutputType>,
) => {
	const FORM_SUBMIT_URL: ComputedRef<string>=computed(() => {
		if ((route.meta.addMode)&&!(route.meta.editMode)) {
			return `/references/citys/`;
		}
		else {

			const city_id: Number=Number(route.params.cityId);
			console.log(city_id);
			return `/references/citys/${city_id}/`;
		}
	});

	pendingModal.open();
	if ((route.meta.addMode)&&!(route.meta.editMode)) {
		try {
			const response: CityResponse=await useClientSideFetch(
				FORM_SUBMIT_URL.value, {method: 'POST', body: event.data}
			)
			toast.add({
				title:
					"City Added Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});

			setTimeout(() => {
				navigateTo({
					name: 'admin-reference-city-edit',
					params: {cityId: response.city_id}
				})
			}, 5000)

		} catch (error: any) {
			const responseError: FetchError=error;
			console.log(error);
			console.log(error.data);
			const errorData: {geoname_id: [any], name: [any], code: [any], ascii_name: [any], country: [any]}=responseError.data;
			for (const error in errorData) {
				switch (error) {
					case 'geoname_id':
						console.log("Geoname ID field has error")
						CityFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("Name field has error")
						CityFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'ascii_name':
						console.log("ASCII Name field has error")
						CityFormRef.value?.setErrors([{name: 'ascii_name', message: `${errorData.ascii_name[0]}`}]);
						break;

					case 'code':
						console.log("Code field has error")
						CityFormRef.value?.setErrors([{name: 'code', message: `${errorData.code[0]}`}]);
						break;

					case 'country':
						console.log("country field has error")
						CityFormRef.value?.setErrors([{name: 'country', message: `${errorData.country[0]}`}]);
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
			pendingModal.close();
		}
	}
	else {
		try {
			const response: CityResponse=await useClientSideFetch(
				FORM_SUBMIT_URL.value, {method: 'PATCH', body: event.data}
			)
			toast.add({
				title:
					"City Updated Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});

			setTimeout(() => {
				navigateTo({
					name: 'admin-reference-city-edit',
					params: {cityId: response.city_id}
				})
			}, 5000)

		} catch (error: any) {
			const responseError: FetchError=error;
			console.log(error);
			console.log(error.data);
			const errorData: {geoname_id: [any], name: [any], iso2: [any], iso3: [any], iso_numeric: [any], continent: [any], area: [any], population: [any]}=responseError.data;
			for (const error in errorData) {
				switch (error) {
					case 'geoname_id':
						console.log("Geoname ID field has error")
						CityFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("City name field has error")
						CityFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'iso2':
						console.log("iso2 field has error")
						CityFormRef.value?.setErrors([{name: 'iso2', message: `${errorData.iso2[0]}`}]);
						break;

					case 'iso3':
						console.log("iso3 field has error")
						CityFormRef.value?.setErrors([{name: 'iso3', message: `${errorData.iso3[0]}`}]);
						break;

					case 'iso_numeric':
						console.log("isonumeric field has error")
						CityFormRef.value?.setErrors([{name: 'iso_numeric', message: `${errorData.iso_numeric[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CityFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CityFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'area':
						console.log("area field has error")
						CityFormRef.value?.setErrors([{name: 'area', message: `${errorData.area[0]}`}]);
						break;

					case 'population':
						console.log("Population field has error")
						CityFormRef.value?.setErrors([{name: 'population', message: `${errorData.population[0]}`}]);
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
			pendingModal.close();
		}
	}

}


const clearAllInputs=async () => {
	const instance=confirmationModal.open({admin: true, title: "Confirm clear all input fields?", description: 'Are you sure you want to clear all input fields?', confirmActionMessage: 'Clear', confirmActionButtonColor: 'info', deletionAction: false})
	const result=await instance.result;
	if (result) {
		CityFormRef.value?.clear();
		CityFormData.value=createEmptyCityForm();
		toast.add({
			title: "All Fields cleared successfully",
			icon: "material-symbols:check-circle",
			color: "neutral",
		});
	}
};

const deleteCity=async (id: number) => {
	console.log(id);


	const instance=confirmationModal.open({admin: true, title: `Delete ${CityFormData.value.name}`, modelType: "City", description: 'Are you sure you want to delete this city? THIS ACTION CANNOT BE UNDONE', name: CityFormData.value.name, confirmActionMessage: 'Delete', confirmActionButtonColor: 'error', deletionAction: true})
	const result=await instance.result;
	if (result) {
		pendingModal.open();
		try {
			const response: CityResponse=await useClientSideFetch(
				`/references/citys/${id}/`, {method: 'DELETE'}
			)
			toast.add({
				title:
					"City Deleted Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});

			console.log(response);

			setTimeout(() => {
				navigateTo({
					name: 'admin-reference-countries',
				})
			}, 4000)

		} catch (error: any) {
			const responseError: FetchError=error;
			const errorData: {geoname_id: [any], name: [any], ascii_name: [any], feature_code: [any], population: [any], timezone: [any]}=responseError.data;
			for (const error in errorData) {
				switch (error) {
					case 'geoname_id':
						console.log("Geoname ID field has error")
						CityFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("City name field has error")
						CityFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'ascii_name':
						console.log("ASCII Name field has error")
						CityFormRef.value?.setErrors([{name: 'ascii_name', message: `${errorData.ascii_name[0]}`}]);
						break;

					case 'feature_code':
						console.log("feature code field has error")
						CityFormRef.value?.setErrors([{name: 'feature_code', message: `${errorData.feature_code[0]}`}]);
						break;

					case 'population':
						console.log("population field has error")
						CityFormRef.value?.setErrors([{name: 'population', message: `${errorData.population[0]}`}]);
						break;

					case 'timezone':
						console.log("timezone field has error")
						CityFormRef.value?.setErrors([{name: 'timezone', message: `${errorData.timezone[0]}`}]);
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
			pendingModal.close();
		}
		CityFormRef.value?.clear();
		CityFormData.value=createEmptyCityForm();
		toast.add({
			title: "All Fields cleared successfully",
			icon: "material-symbols:check-circle",
			color: "neutral",
		});
	}
	pendingModal.close();
};

onMounted(async () => {
	const countryListResponse: {
		country_id: number;
		name: string;
	}[]=await useClientSideFetch(
		`/references/countries/countrieslist/`);
	countryList.value=countryListResponse;
	if (!(route.meta.addMode)&&(route.meta.editMode)) {
		console.log("Calling City API")
		dataLoading.value=true;
		console.log(cityId);
		try {
			const response: CityResponse=await useClientSideFetch(`/references/citys/${cityId}/`);
			console.log(response);
			console.log(CityFormData.value);
			CityFormData.value=response;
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
