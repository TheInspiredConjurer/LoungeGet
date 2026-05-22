<template>
	<section id="users_listing">
		<div class="grid grid-cols-1">
			<UCard :ui="{ root: 'min-h-full' }">
				<template #header>
					<div
						class="w-full flex flex-col lg:flex-row gap-5 justify-between">
						<h1
							class="text-center text-4xl sm:text-5xl lg:text-2xl font-semibold text-gray-900 truncate">
							Users
						</h1>
						<UButton
							color="info"
							size="xl"
							label="View Moderation Queue"
							to="/admin/users/moderation-queue/"
							leadingIcon="i-lucide-eye"
							:ui="{
								base: 'justify-center lg:justify-start',
							}" />
					</div>
				</template>

				<template #default>
					<div class="w-full mb-4 flex gap-4">
						<UInput
							color="info"
							v-model="globalFilter"
							placeholder="Search by username, full name, email, country..."
							class="w-full"
							size="xl" />
					</div>
					<UTable
						ref="usersTable"
						:data="usersData"
						:columns="UsersDataColumns"
						v-model:global-filter="globalFilter"
						v-model:pagination="UsersPagination"
						:pagination-options="{
							getPaginationRowModel:
								getPaginationRowModel(),
						}"
						class="flex-1 h-full [&_tbody_tr:hover]:bg-info-500/10 dark:[&_tbody_tr:hover]:bg-info/25 [&_tbody_tr]:transition-colors [&_tbody_tr]:duration-200 ease-in-out" />
				</template>

				<template #footer>
					<div
						class="flex flex-col lg:flex-row items-center lg:items-center justify-between w-full gap-10 lg:gap-0">
						<div
							class="flex items-center gap-2 mt-4 lg:mt-0">
							<USelect
								color="info"
								v-model="PageSize"
								:items="PageSizeOptions"
								:ui="{
									trailingIcon:
										'group-data-[state=open]:rotate-180 transition-transform duration-200',
								}"
								@update:model-value="
									usersTable?.tableApi.setPageSize(PageSize)
								"
								class="w-18" />
							<h3 class="font-medium">per page</h3>
						</div>
						<div>
							<UPagination
								color="info"
								active-color="info"
								:page="
									(usersTable?.tableApi?.getState()
										.pagination.pageIndex ?? 0) + 1
								"
								:items-per-page="
									usersTable?.tableApi?.getState()
										.pagination.pageSize
								"
								:total="
									usersTable?.tableApi?.getFilteredRowModel()
										.rows.length
								"
								@update:page="
									(p) =>
										usersTable?.tableApi?.setPageIndex(
											p - 1,
										)
								" />
						</div>
					</div>
				</template>
			</UCard>
		</div>
	</section>
</template>

<script setup lang="ts">
import { DUMMY_USER_DATA } from "~~/data/dummy-data";
import type { Ref } from "vue";
import { h, resolveComponent } from "vue";
import {
	getPaginationRowModel,
	type ColumnDef,
} from "@tanstack/vue-table";
useSeoMeta({ title: "Users List" });

definePageMeta({
	title: "users_list",
	layout: "admin-facing",
});

type User = {
	id: number;
	uuid: string;
	createdAt: string;
	lastActiveAt: string;
	username: string;
	first_name: string;
	middle_name: string | null;
	last_name: string;
	email: string;
	phone_number: string;
	role: "ADMIN" | "USER";
	status: "ACTIVE" | "INACTIVE";
	country: string;
	isEmailVerified: boolean;
	isPhoneVerified: boolean;
	avatar: string;
	totalBlogs: number;
	totalReviews: number;
	reportCount: number;
};

const usersData: Ref<User[]> = ref<User[]>(
	DUMMY_USER_DATA as User[],
);

const UsersDataColumns: ColumnDef<User>[] = [
	{
		accessorKey: "id",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "ID",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		meta: {
			class: { th: "pe-10", td: "font-bold text-xl pe-10" },
		},
	},
	{
		accessorKey: "createdAt",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				label: "Joined",
				variant: "ghost",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) =>
			new Intl.DateTimeFormat("en-IN", {
				day: "2-digit",
				month: "short",
				year: "numeric",
			}).format(new Date(cell.getValue() as string)),
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "lastActiveAt",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				label: "Last Active",
				variant: "ghost",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) =>
			new Intl.DateTimeFormat("en-IN", {
				day: "2-digit",
				month: "short",
				year: "numeric",
			}).format(new Date(cell.getValue() as string)),
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "username",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "UserName",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ row }) =>
			h(
				resolveComponent("NuxtLink"),
				{
					to: `/admin/users/${row.original.uuid}`,
					class:
						"focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:text-info hover:text-info focus-visible:font-bold hover:font-bold transition-all duration-200 ease-in-out",
				},
				() => row.original.username,
			),
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		id: "fullName",
		accessorFn: (user) => {
			return `${user.first_name ?? ""} ${user.middle_name ?? ""} ${user.last_name ?? ""}`;
		},
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Name",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ row }) =>
			h(
				resolveComponent("NuxtLink"),
				{
					to: `/admin/users/${row.original.uuid}`,
					class:
						"focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-info focus-visible:text-info hover:text-info focus-visible:font-bold hover:font-bold transition-all duration-200 ease-in-out",
				},
				() =>
					`${row.original.first_name ?? ""} ${row.original.middle_name ?? ""} ${row.original.last_name ?? ""}`,
			),
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "email",

		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Email",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "role",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Role",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) => {
			const role = cell.getValue() as User["role"];

			const color = role === "ADMIN" ? "error" : "neutral";
			const icon =
				role === "ADMIN"
					? "clarity:administrator-solid"
					: "i-lucide-user";

			return h(resolveComponent("UBadge"), {
				label: role,
				color,
				icon,
				variant: "solid",
				class: "capitalize rounded-full",
			});
		},
		sortingFn: (rowA, rowB) => {
			const orderMap: Record<User["role"], number> = {
				ADMIN: 2,
				USER: 1,
			};

			return (
				orderMap[rowA.original.role] -
				orderMap[rowB.original.role]
			);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "isEmailVerified",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Email Verified?",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) => {
			const verifiedEmail =
				cell.getValue() as User["isEmailVerified"];

			const color =
				verifiedEmail === true ? "success" : "error";
			const icon =
				verifiedEmail === true
					? "material-symbols:check-circle"
					: "i-lucide-x-circle";

			return h(resolveComponent("UBadge"), {
				color,
				icon,
				variant: "subtle",
				class: "capitalize rounded-full",
				size: "xl",
			});
		},
		sortingFn: (rowA, rowB) => {
			return (
				Number(rowA.original.isEmailVerified) -
				Number(rowB.original.isEmailVerified)
			);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-center text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "isPhoneVerified",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Phone Verified?",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) => {
			const verifiedPhoneNumber =
				cell.getValue() as User["isPhoneVerified"];

			const color =
				verifiedPhoneNumber === true ? "success" : "error";
			const icon =
				verifiedPhoneNumber === true
					? "material-symbols:check-circle"
					: "i-lucide-x-circle";

			return h(resolveComponent("UBadge"), {
				color,
				icon,
				variant: "subtle",
				class: "capitalize rounded-full",
				size: "xl",
			});
		},
		sortingFn: (rowA, rowB) => {
			return (
				Number(rowA.original.isPhoneVerified) -
				Number(rowB.original.isPhoneVerified)
			);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-center text-xl pe-30",
			},
		},
	},
	{
		accessorKey: "status",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Status",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) => {
			const status = cell.getValue() as User["status"];

			const color =
				status === "ACTIVE" ? "success" : "warning";
			const icon =
				status === "ACTIVE"
					? "clarity:administrator-solid"
					: "i-lucide-user";

			return h(resolveComponent("UBadge"), {
				label: status,
				color,
				icon,
				variant: "solid",
				class: "capitalize rounded-full",
			});
		},
		sortingFn: (rowA, rowB) => {
			const orderMap: Record<User["status"], number> = {
				INACTIVE: 2,
				ACTIVE: 1,
			};

			return (
				orderMap[rowA.original.status] -
				orderMap[rowB.original.status]
			);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		id: "activity",
		header: "Activity",
		cell: ({ row }) => {
			const user = row.original;
			return h("div", { class: "flex flex-wrap gap-2" }, [
				h(resolveComponent("UBadge"), {
					label: `${user.totalBlogs} Blogs`,
					variant: "subtle",
					color: "info",
					size: "xl",
				}),
				h(resolveComponent("UBadge"), {
					label: `${user.totalReviews} Reviews`,
					class: "capitalize",
					variant: "subtle",
					color: "info",
					size: "xl",
				}),
			]);
		},
		meta: { class: { th: "pe-30", td: "text-xl" } },
	},

	{
		accessorKey: "reportCount",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				label: "Reports",
				variant: "ghost",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) => {
			const count = cell.getValue() as number;

			return h(resolveComponent("UBadge"), {
				label: count,
				color: getColor(count),
				variant: "soft",
				size: "xl",
				class: "font-bold p-3",
			});
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-center text-xl pe-30",
			},
		},
	},

	{
		accessorKey: "country",
		header: ({ column }) => {
			const isSorted = column.getIsSorted();

			return h(resolveComponent("UButton"), {
				color: "neutral",
				variant: "ghost",
				label: "Country",
				icon: isSorted
					? isSorted === "asc"
						? "i-lucide-arrow-up-narrow-wide"
						: "i-lucide-arrow-down-wide-narrow"
					: "i-lucide-arrow-up-down",
				class: "-mx-2.5",
				onClick: () =>
					column.toggleSorting(
						column.getIsSorted() === "asc",
					),
			});
		},
		cell: ({ cell }) => {
			const code = cell.getValue() as string;

			return h("span", {}, `${getCountryNameFromISOAlpha2Code(code)}`);
		},
		meta: {
			class: {
				th: "pe-30",
				td: "font-medium text-xl pe-30",
			},
		},
	},
	{
		id: "actions",
		header: "Actions",
		cell: ({ row }) => {
			return h(
				"span",
				{ class: "flex items-center justify-center gap-4" },
				[
					h(resolveComponent("UButton"), {
						type: "button",
						icon: "i-lucide-eye",
						variant: "subtle",
						color: "info",
						to: `/users/${row.original.uuid}`,
					}),
					h(resolveComponent("UButton"), {
						type: "button",
						icon: "material-symbols:delete-forever-outline",
						variant: "subtle",
						color: "error",
						ui: {
							base: "cursor-pointer group focus-visible:bg-red-200 dark:focus-visible:bg-red/60",
							leadingIcon: "dark:group-focus:text-white",
						},
						onClick: () => {
							console.log(
								"Deleting user with uuid --> ",
								row.original.uuid,
							);
						},
					}),
				],
			);
		},
		meta: {
			class: { th: "text-center", td: "text-center gap-2" },
		},
	},
];

const globalFilter = ref("");
const PageSize = ref(5);
const UsersPagination = ref({
	pageIndex: 0,
	pageSize: PageSize.value,
});

const PageSizeOptions = ref([5, 10, 20, 50, 100]);

watch(PageSize, (newSize) => {
	UsersPagination.value.pageSize = newSize;
	UsersPagination.value.pageIndex = 0; // reset to first page (recommended)
});

const usersTable = useTemplateRef("usersTable");

const getColor = (number: number): string => {
	if (number == 0) {
		return "neutral";
	} else if (number > 0 && number < 10) {
		return "warning";
	} else if (number > 10) {
		return "error";
	}
	return "null";
};
</script>

<style lang="scss" scoped></style>
