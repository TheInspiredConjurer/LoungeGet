<template>
	<section id="subdivision_add_or_edit" v-if="dataLoading">
		<SkeletonsIndividualEntityLoading />
	</section>
	<section id="subdivision_add_or_edit" v-else>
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
								? SubdivisionFormData.name
								:"Add Subdivision"
						}}
					</h1>

					<UButton color="error" size="xl" label="Delete" type="button"
						leadingIcon="material-symbols:delete-forever-outline" :ui="{
							base: 'justify-center lg:justify-start cursor-pointer ',
						}" @click="deleteSubdivision(subdivisionId)" v-if="route.meta.editMode" />
				</div>
			</template>

			<template #default>
				<UForm :schema="NewSubdivisionAddSchema" :state="SubdivisionFormData" @error="findErrors"
					@submit="handleAddNewSubdivisionOrUpdateExistingSubdivision" ref="SubdivisionFormRef"
					class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">
					<UFormField label="Subdivision ID" name="id" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model="SubdivisionFormData.subdivision_id"
							placeholder="This field will be automatically populated. No value is needed to enter" color="info"
							size="xl" disabled class="w-full" />
					</UFormField>
					<UFormField label="Geoname ID" name="geoname_id" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.number="SubdivisionFormData.geoname_id" placeholder="Enter Geoname ID" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="SubdivisionFormData.geoname_id" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {SubdivisionFormData.geoname_id=undefined; SubdivisionFormRef?.clear('geoname_id')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="Subdivision Name" name="name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="SubdivisionFormData.name" placeholder="Enter subdivision name" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="SubdivisionFormData.name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {SubdivisionFormData.name=undefined; SubdivisionFormRef?.clear('name')}" />
							</template>
						</UInput>
					</UFormField>



					<UFormField label="Code" name="code" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="SubdivisionFormData.code" placeholder="Enter subdivision code" color="info"
							size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="SubdivisionFormData.code" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {SubdivisionFormData.code=undefined; SubdivisionFormRef?.clear('code')}" />
							</template>
						</UInput>
					</UFormField>


					<UFormField label="ASCII Name" name="ascii_name" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<UInput v-model.trim.nullable="SubdivisionFormData.ascii_name" placeholder="Enter subdivision ASCII name"
							color="info" size="xl" class="w-full" :ui="{trailing: 'pe-1'}">
							<template v-if="SubdivisionFormData.ascii_name" #trailing>
								<UButton color="info" variant="subtle" size="sm" icon="i-lucide-circle-x" aria-label="Clear input"
									@click="() => {SubdivisionFormData.ascii_name=undefined; SubdivisionFormRef?.clear('ascii_name')}" />
							</template>
						</UInput>
					</UFormField>



					<UFormField label="Country" name="country" :ui="{
						root: 'col-span-12 lg:col-span-1',
						labelWrapper:
							'justify-center lg:justify-start',
					}">
						<USelectMenu v-model="SubdivisionFormData.country" size="xl" color="info" :items="countryList"
							value-key="country_id" label-key="name" clear clear-icon="material-symbols:delete-forever-outline"
							icon="material-symbols:globe-uk-sharp" :search-input="{icon: 'i-lucide-search'}"
							placeholder="Select parent country" class="w-full"
							@clear="() => {SubdivisionFormData.country=undefined; SubdivisionFormRef?.clear('country')}" :ui="{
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
import type {SubdivisionResponse} from "~/types/reference";
import type {SelectMenuItem, FormSubmitEvent} from '@nuxt/ui'
import {FetchError} from "ofetch";
import {ModalsConfirmationModal, ModalsPendingModal} from "#components";

const pendingModal=useOverlay().create(ModalsPendingModal);
const confirmationModal=useOverlay().create(ModalsConfirmationModal);

const route=useRoute();
const subdivisionId=Number(route.params.subdivisionId);

const findErrors=(error: any) => {
	console.log("Hi");
	console.log(SubdivisionFormData.value.country);
	console.log(error)
	console.log(SubdivisionFormRef.value?.errors);
}
definePageMeta({
	layout: "admin-facing",
});
const toast=useToast();
const SubdivisionFormRef=useTemplateRef('SubdivisionFormRef');
const dataLoading: Ref<boolean>=ref(false);
const countryList: Ref<SelectMenuItem[]|undefined>=ref(undefined);

const NewSubdivisionAddSchema=z.object({
	subdivision_id: z.number().optional(),
	geoname_id: z.number("Geoname ID is required and must be a number").int("Geoname ID must be a natural number").positive("Geoname ID cannot be negative"),
	name: z
		.string("Subdivision name is required")
		.trim()
		.min(2, "Subdivision name must be at least 2 characters"),

	code: z
		.string("Code is required")
		.trim()
		.max(10, "Code cannot be greater than 10 characters"),

	ascii_name: z
		.string("ASCII Name is required")
		.trim()
		.min(2, "ASCII Name must be at least 2 characters"),

	country: z.number("Country is required and must be a number"),

	cities: z.array(z.object({
		city_id: z.number(),
		name: z.string(),
	})).optional(),
});


type SubdivisionFormInputType=z.input<typeof NewSubdivisionAddSchema>;
type SubdivisionFormOutputType=z.output<typeof NewSubdivisionAddSchema>;

const createEmptySubdivisionForm=(): Partial<SubdivisionFormInputType> => ({
	subdivision_id: undefined,
	geoname_id: undefined,
	country: undefined,
	name: undefined,
	code: undefined,
	ascii_name: undefined,
	cities: undefined,
});


const SubdivisionFormData: Ref<Partial<SubdivisionFormInputType>>=ref(
	createEmptySubdivisionForm(),
);

useHead({
	title: () => route.meta.editMode? `Editing ${SubdivisionFormData.value.name}`:"Add New Subdivision",
})


const handleAddNewSubdivisionOrUpdateExistingSubdivision=async (
	event: FormSubmitEvent<SubdivisionFormOutputType>,
) => {
	const FORM_SUBMIT_URL: ComputedRef<string>=computed(() => {
		if ((route.meta.addMode)&&!(route.meta.editMode)) {
			return `/references/subdivisions/`;
		}
		else {

			const subdivision_id: Number=Number(route.params.subdivisionId);
			console.log(subdivision_id);
			return `/references/subdivisions/${subdivision_id}/`;
		}
	});

	pendingModal.open();
	if ((route.meta.addMode)&&!(route.meta.editMode)) {
		try {
			const response: SubdivisionResponse=await useClientSideFetch(
				FORM_SUBMIT_URL.value, {method: 'POST', body: event.data}
			)
			toast.add({
				title:
					"Subdivision Added Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});

			setTimeout(() => {
				navigateTo({
					name: 'admin-reference-subdivision-edit',
					params: {subdivisionId: response.subdivision_id}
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
						SubdivisionFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("Name field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'ascii_name':
						console.log("ASCII Name field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'ascii_name', message: `${errorData.ascii_name[0]}`}]);
						break;

					case 'code':
						console.log("Code field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'code', message: `${errorData.code[0]}`}]);
						break;

					case 'country':
						console.log("country field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'country', message: `${errorData.country[0]}`}]);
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
			const response: SubdivisionResponse=await useClientSideFetch(
				FORM_SUBMIT_URL.value, {method: 'PATCH', body: event.data}
			)
			toast.add({
				title:
					"Subdivision Updated Successfully!",
				icon: "material-symbols:check-circle",
				color: "success",
				duration: 5000,
			});

			setTimeout(() => {
				navigateTo({
					name: 'admin-reference-subdivision-edit',
					params: {subdivisionId: response.subdivision_id}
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
						SubdivisionFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("Subdivision name field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'iso2':
						console.log("iso2 field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'iso2', message: `${errorData.iso2[0]}`}]);
						break;

					case 'iso3':
						console.log("iso3 field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'iso3', message: `${errorData.iso3[0]}`}]);
						break;

					case 'iso_numeric':
						console.log("isonumeric field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'iso_numeric', message: `${errorData.iso_numeric[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'area':
						console.log("area field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'area', message: `${errorData.area[0]}`}]);
						break;

					case 'population':
						console.log("Population field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'population', message: `${errorData.population[0]}`}]);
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
		SubdivisionFormRef.value?.clear();
		SubdivisionFormData.value=createEmptySubdivisionForm();
		toast.add({
			title: "All Fields cleared successfully",
			icon: "material-symbols:check-circle",
			color: "neutral",
		});
	}
};

const deleteSubdivision=async (id: number) => {
	console.log(id);


	const instance=confirmationModal.open({admin: true, title: `Delete ${SubdivisionFormData.value.name}`, modelType: "Subdivision", description: 'Are you sure you want to delete this subdivision? THIS ACTION CANNOT BE UNDONE', name: SubdivisionFormData.value.name, confirmActionMessage: 'Delete', confirmActionButtonColor: 'error', deletionAction: true})
	const result=await instance.result;
	if (result) {
		pendingModal.open();
		try {
			const response: SubdivisionResponse=await useClientSideFetch(
				`/references/subdivisions/${id}/`, {method: 'DELETE'}
			)
			toast.add({
				title:
					"Subdivision Deleted Successfully!",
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
						SubdivisionFormRef.value?.setErrors([{name: 'geoname_id', message: `${errorData.geoname_id[0]}`}]);
						break;

					case 'name':
						console.log("Subdivision name field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'name', message: `${errorData.name[0]}`}]);
						break;

					case 'iso2':
						console.log("iso2 field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'iso2', message: `${errorData.iso2[0]}`}]);
						break;

					case 'iso3':
						console.log("iso3 field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'iso3', message: `${errorData.iso3[0]}`}]);
						break;

					case 'iso_numeric':
						console.log("isonumeric field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'iso_numeric', message: `${errorData.iso_numeric[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'continent':
						console.log("continent field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'continent', message: `${errorData.continent[0]}`}]);
						break;

					case 'area':
						console.log("area field has error")
						SubdivisionFormRef.value?.setErrors([{name: 'area', message: `${errorData.area[0]}`}]);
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
		SubdivisionFormRef.value?.clear();
		SubdivisionFormData.value=createEmptySubdivisionForm();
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
	console.log(countryList.value);
	if (!(route.meta.addMode)&&(route.meta.editMode)) {
		console.log("Calling Subdivision API")
		dataLoading.value=true;
		console.log(subdivisionId);
		try {
			const response: SubdivisionResponse=await useClientSideFetch(`/references/subdivisions/${subdivisionId}/`);
			console.log(response);
			console.log(SubdivisionFormData.value);
			SubdivisionFormData.value=response;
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
