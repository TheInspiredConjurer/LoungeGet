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
								? CountryFormData.name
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
				<UForm :schema="NewCountryAddSchema" :state="CountryFormData"
					@submit="handleAddNewCountryOrUpdateExistingCountry" ref="CountryFormRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField label="Country ID" name="id" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="CountryFormData.country_id"
							placeholder="This field will be automatically populated. No value is needed to enter" color="info"
							size="xl" disabled class="w-full" />
					</UFormField>
					<UFormField label="Geoname ID" name="geoname_id" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="CountryFormData.geoname_id" placeholder="Enter Geoname ID" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.geoname_id" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.geoname_id=undefined; CountryFormRef?.clear('geoname_id')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Country Name" name="name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="CountryFormData.name" placeholder="Enter country name" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.name=undefined; CountryFormRef?.clear('name')}" />
							</template>
						</UInput>
					</UFormField>



					<UFormField label="Capital City" name="capital" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="CountryFormData.capital" placeholder="Enter capital city name" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.capital" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.capital=undefined; CountryFormRef?.clear('capital')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="ISO 2 Code" name="iso2" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="CountryFormData.iso2" placeholder="Enter ISO 2 Code" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.iso2" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.iso2=undefined; CountryFormRef?.clear('iso2')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="ISO 3 Code" name="iso3" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="CountryFormData.iso3" placeholder="Enter ISO 3 Code" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.iso3" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.iso3=undefined; CountryFormRef?.clear('iso3')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="ISO Numeric Code" name="iso_numeric" :ui="{
						root: 'col-span-12 lg:col-span-1',
					}">
						<UInput v-model.trim="CountryFormData.iso_numeric" placeholder="Enter ISO Numeric Code" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.iso_numeric" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.iso_numeric=undefined; CountryFormRef?.clear('iso_numeric')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Continent" name="continent" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="CountryFormData.continent" size="xl" color="info" :items="ContinentTypesList" clear
							value-key="value" clear-icon="material-symbols:delete-forever-outline"
							icon="material-symbols:globe-uk-sharp" :search-input="{icon: 'i-lucide-search'}"
							placeholder="Select continent" class="w-full"
							@clear="() => {CountryFormData.continent=undefined; CountryFormRef?.clear('continent')}" :ui="{
								trailingIcon: 'group-data-[state=open]:rotate-180 transition-transform duration-200',
								trailingClear: 'text-info dark:text-gray-400'
							}" />
					</UFormField>


					<UFormField label="Area" name="area_sq_km" hint=" (in sq. km.)" :ui="{
						root: 'col-span-12 lg:col-span-1',
					}">
						<UInput v-model.trim="CountryFormData.area_sq_km" placeholder="Enter Country area (in sq.km.)" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.area_sq_km" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.area_sq_km=undefined; CountryFormRef?.clear('area_sq_km')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Population" name="population" hint="Do not use comma separators" :ui="{
						root: 'col-span-12 lg:col-span-1',
					}">
						<UInput v-model.trim="CountryFormData.population" placeholder="Enter Population size" size="xl" color="info"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.area_sq_km" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.population=undefined; CountryFormRef?.clear('population')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="TLD (Top-Level Domain)" name="tld" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="CountryFormData.tld" placeholder="Enter Country TLD" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.tld" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.tld=undefined; CountryFormRef?.clear('tld')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Currency Code" name="currency_code" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="CountryFormData.currency_code" placeholder="Enter Currency Code" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.currency_code" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.currency_code=undefined; CountryFormRef?.clear('currency_code')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Currency Name" name="currency_name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="CountryFormData.currency_name" placeholder="Enter Currency Name" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.currency_name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.currency_name=undefined; CountryFormRef?.clear('currency_name')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Phone Prefix" name="phone_prefix" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim="CountryFormData.phone_prefix" placeholder="Enter Phone Prefix" color="info" size="xl"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.phone_prefix" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.phone_prefix=undefined; CountryFormRef?.clear('phone_prefix')}" />
							</template>
						</UInput>
					</UFormField>



					<UFormField label="Languages" name="languages" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="CountryFormData.languages"
							placeholder="Enter Languages spoken in the country, as an array of strings. E.g. ['HI', 'EN']" color="info" size="lg"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.languages" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.languages=undefined; CountryFormRef?.clear('languages')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="neighbours" name="neighbours" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="CountryFormData.neighbours"
							placeholder="Enter neighbouring country ISO codes, as an array of strings. E.g. ['PA', 'US']" color="info" size="lg"
							class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="CountryFormData.neighbours" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {CountryFormData.neighbours=undefined; CountryFormRef?.clear('neighbours')}" />
							</template>
						</UInput>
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
import type {CountryResponse} from "~/types/reference";
import type {SelectMenuItem, FormSubmitEvent} from '@nuxt/ui'
import {FetchError} from "ofetch";
import {ModalsConfirmationModal, ModalsPendingModal} from "#components";

const pendingModal=useOverlay().create(ModalsPendingModal);
const confirmationModal=useOverlay().create(ModalsConfirmationModal);

const route=useRoute();
const countryId=Number(route.params.countryId);


definePageMeta({
	layout: "admin-facing",
});
const toast=useToast();
const CountryFormRef=useTemplateRef('CountryFormRef');
const dataLoading: Ref<boolean>=ref(false);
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
	country_id: z.number().optional(),
	geoname_id: z.number("Geoname ID is required and must be a number").int("Geoname ID must be a natural number").positive("Geoname ID cannot be negative"),
	iso2: z
		.string("ISO2 Code is required").trim().regex(/^[A-za-z]+$/, "ISO2 code must be a string and only consist of characters")
		.uppercase("ISO2 code must always be in uppercase")
		.length(2, "ISO2 code must be exactly 2 characters"),

	iso3: z
		.string("ISO3 code is required")
		.trim()
		.uppercase("ISO3 code must always be in uppercase")
		.length(3, "ISO3 code must be exactly 3 characters"),


	iso_numeric: z.coerce
		.number<string>("ISO Numeric code must be a number").positive("ISO Numeric code cannot be negative or 0"),

	name: z
		.string("Country name is required")
		.trim()
		.min(2, "Country name must be at least 2 characters"),

	capital: z
		.string()
		.trim()
		.min(2, "Capital city name must be at least 2 characters").optional(),

	continent: z.enum(["AF", "AN", "AS", "EU", "NA", "OC", "SA"], "Please choose an appropriate continent"),

	area_sq_km: z.coerce
		.number<string>("Area in sq. km. must be a number")
		.min(0, "Area in sq. km. cannot be negative")
		.max(9999999999999.99, "Area in sq. km. cannot exceed 9999999999999.99")
		.refine(
			(area) => Number.isInteger(area*100),
			{
				message: "Maximum 2 decimal places allowed",
			}
		),

	population: z.coerce
		.number<string>("Population must be a number")
		.min(0, "Population cannot be negative or 0")
		.max(9999999999999, "Population count cannot exceed 9999999999999.99").optional(),


	tld: z.union([
		z.string().regex(/^\.[a-z]{2}$/, "Please enter a proper TLD format"),
		z.literal(""),
	]).optional(),


	currency_code: z
		.string("Currency Code must be a string")
		.uppercase("Currency code must always be in uppercase")
		.length(3, "Currency code must be exactly 3 characters").optional(),

	currency_name: z
		.string("Currency Name must be a string")
		.trim()
		.optional(),


	phone_prefix: z
		.string("Phone Prefix must be a string")
		.trim()
		.optional(),


	languages: z.string().transform((value, ctx) => {
		if (value.trim().length===0) {
			return undefined;
		}

		try {
			const parsed: unknown=JSON.parse(value);
			const result=z.array(z.string()).safeParse(parsed);

			if (!result.success) {
				ctx.addIssue({
					code: "custom",
					message: "Please enter a valid JSON array of strings."
				});
				return z.NEVER;
			}

			return result.data;
		} catch {
			ctx.addIssue({
				code: "custom",
				message: "Invalid JSON. Please enter a valid array of strings."
			});
			return z.NEVER;
		}
	}).optional(),


	neighbours: z.string().transform((value, ctx) => {
		if (value.trim().length===0) {
			return undefined;
		}

		try {
			const parsed: unknown=JSON.parse(value);
			const result=z.array(z.string()).safeParse(parsed);

			if (!result.success) {
				ctx.addIssue({
					code: "custom",
					message: "Please enter a valid JSON array of strings."
				});
				return z.NEVER;
			}

			return result.data;
		} catch {
			ctx.addIssue({
				code: "custom",
				message: "Invalid JSON. Please enter a valid array of strings."
			});
			return z.NEVER;
		}
	}).optional(),


});


type CountryFormInputType=z.input<typeof NewCountryAddSchema>;
type CountryFormOutputType=z.output<typeof NewCountryAddSchema>;

const createEmptyCountryForm=(): Partial<CountryFormInputType> => ({
	country_id: undefined,
	geoname_id: undefined,
	iso2: undefined,
	iso3: undefined,
	name: undefined,
	capital: undefined,
	iso_numeric: undefined,
	continent: undefined,
	area_sq_km: undefined,
	population: undefined,
	tld: undefined,
	currency_code: undefined,
	currency_name: undefined,
	phone_prefix: undefined,
	languages: undefined,
	neighbours: undefined
});


const CountryFormData: Ref<Partial<CountryFormInputType>>=ref(
	createEmptyCountryForm(),
);

useHead({
	title: () => route.meta.editMode? `Editing ${CountryFormData.value.name}`:"Add New Country",
})


const handleAddNewCountryOrUpdateExistingCountry=async (
	event: FormSubmitEvent<CountryFormOutputType>,
) => {
	const FORM_SUBMIT_URL: ComputedRef<string>=computed(() => {
		if ((route.meta.addMode)&&!(route.meta.editMode)) {
			return `/references/countries/`;
		}
		else {
			
			const country_id: Number=Number(route.params.countryId);
			console.log(country_id);
			return `/references/countries/${country_id}/`;
		}
	});

	pendingModal.open();
	if ((route.meta.addMode)&&!(route.meta.editMode)) {
		try {
			const response: CountryResponse=await useClientSideFetch(
				FORM_SUBMIT_URL.value, {method: 'POST', body: event.data}
			)
			toast.add({
				title:
					"Country Added Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});

			setTimeout(() => {
				navigateTo({
					name: 'admin-reference-country-edit',
					params: {countryId: response.country_id}
				})
			}, 5000)

		} catch (error: any) {
			const responseError: FetchError=error;
			console.log(error);
			console.log(error.data);
			const errorData: {geoname_id: [any], name: [any], iso2: [any], iso3: [any], iso_numeric: [any], continent: [any], area: [any]}=responseError.data;
			for (const error in errorData) {
				switch (error) {
					case 'geoname_id':
						console.log("Geoname ID field has error")
						CountryFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("Country name field has error")
						CountryFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'iso2':
						console.log("iso2 field has error")
						CountryFormRef.value?.setErrors([{name: 'iso2', message: `${errorData.iso2[0]}`}]);
						break;

					case 'iso3':
						console.log("iso3 field has error")
						CountryFormRef.value?.setErrors([{name: 'iso3', message: `${errorData.iso3[0]}`}]);
						break;

					case 'iso_numeric':
						console.log("isonumeric field has error")
						CountryFormRef.value?.setErrors([{name: 'iso_numeric', message: `${errorData.iso_numeric[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CountryFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CountryFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'area':
						console.log("area field has error")
						CountryFormRef.value?.setErrors([{name: 'area', message: `${errorData.area[0]}`}]);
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
			const response: CountryResponse=await useClientSideFetch(
				FORM_SUBMIT_URL.value, {method: 'PATCH', body: event.data}
			)
			toast.add({
				title:
					"Country Updated Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});

			setTimeout(() => {
				navigateTo({
					name: 'admin-reference-country-edit',
					params: {countryId: response.country_id}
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
						CountryFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("Country name field has error")
						CountryFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'iso2':
						console.log("iso2 field has error")
						CountryFormRef.value?.setErrors([{name: 'iso2', message: `${errorData.iso2[0]}`}]);
						break;

					case 'iso3':
						console.log("iso3 field has error")
						CountryFormRef.value?.setErrors([{name: 'iso3', message: `${errorData.iso3[0]}`}]);
						break;

					case 'iso_numeric':
						console.log("isonumeric field has error")
						CountryFormRef.value?.setErrors([{name: 'iso_numeric', message: `${errorData.iso_numeric[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CountryFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CountryFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'area':
						console.log("area field has error")
						CountryFormRef.value?.setErrors([{name: 'area', message: `${errorData.area[0]}`}]);
						break;

					case 'population':
						console.log("Population field has error")
						CountryFormRef.value?.setErrors([{name: 'population', message: `${errorData.population[0]}`}]);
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
		CountryFormRef.value?.clear();
		CountryFormData.value=createEmptyCountryForm();
		toast.add({
			title: "All Fields cleared successfully",
			icon: "material-symbols:check-circle",
			color: "neutral",
		});
	}
};

const deleteCountry=async (id: number) => {
	console.log(id);


	const instance=confirmationModal.open({admin: true, title: `Delete ${CountryFormData.value.name}`, modelType: "Country", description: 'Are you sure you want to delete this country? THIS ACTION CANNOT BE UNDONE', name: CountryFormData.value.name, confirmActionMessage: 'Delete', confirmActionButtonColor: 'error', deletionAction: true})
	const result=await instance.result;
	if (result) {
		pendingModal.open();
		try {
			const response: CountryResponse=await useClientSideFetch(
				`/references/countries/${id}/`, {method: 'DELETE'}
			)
			toast.add({
				title:
					"Country Deleted Successfully!",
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
			const errorData: {geoname_id: [any], name: [any], iso2: [any], iso3: [any], iso_numeric: [any], continent: [any], area: [any]}=responseError.data;
			for (const error in errorData) {
				switch (error) {
					case 'geoname_id':
						console.log("Geoname ID field has error")
						CountryFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("Country name field has error")
						CountryFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'iso2':
						console.log("iso2 field has error")
						CountryFormRef.value?.setErrors([{name: 'iso2', message: `${errorData.iso2[0]}`}]);
						break;

					case 'iso3':
						console.log("iso3 field has error")
						CountryFormRef.value?.setErrors([{name: 'iso3', message: `${errorData.iso3[0]}`}]);
						break;

					case 'iso_numeric':
						console.log("isonumeric field has error")
						CountryFormRef.value?.setErrors([{name: 'iso_numeric', message: `${errorData.iso_numeric[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CountryFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						CountryFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'area':
						console.log("area field has error")
						CountryFormRef.value?.setErrors([{name: 'area', message: `${errorData.area[0]}`}]);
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
		CountryFormRef.value?.clear();
		CountryFormData.value=createEmptyCountryForm();
		toast.add({
			title: "All Fields cleared successfully",
			icon: "material-symbols:check-circle",
			color: "neutral",
		});
	}
	pendingModal.close();
};

onMounted(async () => {
	if (!(route.meta.addMode)&&(route.meta.editMode)) {
		console.log("Calling Country API")
		dataLoading.value=true;
		console.log(countryId);
		try {
			const response: CountryResponse=await useClientSideFetch(`/references/countries/${countryId}/`);
			console.log(response);
			console.log(CountryFormData.value);
			CountryFormData.value={
				...response,
				population: String(response.population),
				area_sq_km: String(response.area_sq_km),
				iso_numeric: String(response.iso_numeric),
				languages: JSON.stringify(response.languages??[]),
				neighbours: JSON.stringify(response.neighbours??[])
			};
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
