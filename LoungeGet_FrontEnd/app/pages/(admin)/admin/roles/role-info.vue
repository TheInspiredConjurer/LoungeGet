<template>
	<section id="role_info">
		<UCard :ui="{ root: 'min-h-full' }">
			<div
				class="flex flex-col h-screen bg-gray-50 dark:bg-gray-900 md:flex-row transition-colors duration-200">
				<div
					:class="[
						'w-full md:w-1/3 bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700 flex flex-col',
						selectedRole && isMobile ? 'hidden' : 'flex',
					]">
					<div
						class="p-4 border-b border-gray-200 dark:border-gray-700">
						<h1
							class="text-xl font-bold text-gray-800 dark:text-gray-100">
							Role Info
						</h1>
						<p
							class="text-sm text-gray-500 dark:text-gray-400">
							Select a role to view its details
						</p>
					</div>

					<div
						class="flex-1 overflow-y-auto divide-y divide-gray-100 dark:divide-gray-700">
						<button
							v-for="role in roles"
							:key="role.id"
							@click="selectRole(role)"
							:class="[
								'w-full text-left p-4 transition-colors flex justify-between items-center',
								selectedRole?.id === role.id
									? 'bg-blue-50 dark:bg-blue-950/40 border-l-4 border-blue-600'
									: 'hover:bg-gray-50 dark:hover:bg-gray-750',
							]">
							<div>
								<p
									:class="[
										'font-semibold transition-colors',
										selectedRole?.id === role.id
											? 'text-blue-600 dark:text-blue-400'
											: 'text-gray-900 dark:text-gray-200',
									]">
									{{ role.name }}
								</p>
								<p
									class="text-xs text-gray-500 dark:text-gray-400 mt-1">
									{{ role.userCount }} users assigned
								</p>
							</div>
							<UIcon
								name="material-symbols:chevron-right"
								class="size-5 transition-colors"
								:class="[
									selectedRole?.id === role.id
										? 'text-blue-600 dark:text-blue-400'
										: 'text-gray-400 dark:text-gray-500',
								]" />
						</button>
					</div>
				</div>

				<div
					:class="[
						'flex-1 flex flex-col bg-gray-50 dark:bg-gray-900',
						!selectedRole && isMobile ? 'hidden' : 'flex',
					]">
					<div
						v-if="selectedRole"
						class="flex-1 flex flex-col overflow-y-auto">
						<div
							class="bg-white dark:bg-gray-800 p-4 border-b border-gray-200 dark:border-gray-700 flex items-center shadow-sm sticky top-0 z-10">
							<button
								@click="selectedRole = null"
								class="mr-3 p-1 rounded-full hover:bg-gray-100 dark:hover:bg-gray-700 md:hidden text-gray-600 dark:text-gray-300">
								<UIcon
									name="material-symbols:arrow-circle-left-outline"
									class="size-10" />
							</button>
							<div>
								<h2
									class="text-xl font-bold text-gray-900 dark:text-gray-100">
									{{ selectedRole.name }}
								</h2>
								<p
									class="text-sm text-gray-500 dark:text-gray-400">
									Role ID: {{ selectedRole.id }}
								</p>
							</div>
						</div>

						<div
							class="p-6 space-y-6 max-w-5xl w-full mx-auto">
							<div
								class="grid grid-cols-1 lg:grid-cols-2 gap-y-4 gap-x-0 lg:gap-4">
								<div
									class="bg-white dark:bg-gray-800 p-4 rounded-xl border border-gray-200 dark:border-gray-700 shadow-sm flex items-center space-x-3">
									<div
										class="p-2 bg-blue-50 dark:bg-blue-950/50 text-blue-600 dark:text-blue-400 rounded-lg">
										<UIcon
											name="i-lucide-calendar-days"
											class="size-6" />
									</div>
									<div>
										<p
											class="text-xs font-medium text-gray-400 dark:text-gray-500 uppercase tracking-wider">
											Created On
										</p>
										<p
											class="text-sm font-semibold text-gray-800 dark:text-gray-200">
											{{ selectedRole.createdAt }}
										</p>
									</div>
								</div>

								<div
									class="bg-white dark:bg-gray-800 p-4 rounded-xl border border-gray-200 dark:border-gray-700 shadow-sm flex items-center space-x-3 sm:col-span-2 lg:col-span-1">
									<div
										class="p-2 bg-blue-50 dark:bg-blue-950/50 text-blue-600 dark:text-blue-400 rounded-lg">
										<UIcon
											name="i-lucide-users"
											class="size-6" />
									</div>
									<div>
										<p
											class="text-xs font-medium text-gray-400 dark:text-gray-500 uppercase tracking-wider">
											Active Users
										</p>
										<p
											class="text-sm font-semibold text-gray-800 dark:text-gray-200">
											{{ selectedRole.userCount }} users
										</p>
									</div>
								</div>
							</div>

							<div
								class="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 shadow-sm p-6">
								<h3
									class="text-lg font-bold text-gray-900 dark:text-gray-100 mb-4 flex items-center">
									<UIcon
										name="mdi:shield-check-outline"
										class="size-5 mr-2 text-blue-600 dark:text-blue-400" />
									Assigned Permissions
								</h3>

								<div class="flex flex-wrap gap-2">
									<span
										v-for="permission in selectedRole.permissions"
										:key="permission"
										class="px-3 py-1.5 bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 text-xs font-medium rounded-md border border-gray-200 dark:border-gray-600 hover:bg-blue-50 dark:hover:bg-blue-950/40 hover:text-blue-700 dark:hover:text-blue-300 hover:border-blue-200 dark:hover:border-blue-800 transition-colors cursor-default">
										{{ permission }}
									</span>
								</div>
							</div>

							<div
								class="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 shadow-sm p-6">
								<div
									class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4">
									<h3
										class="text-lg font-bold text-gray-900 dark:text-gray-100 flex items-center">
										<UIcon
											name="i-lucide-users"
											class="size-5 mr-2 text-blue-600 dark:text-blue-400" />
										Assigned Users
									</h3>
									<span
										class="text-xs font-medium px-2.5 py-1 rounded-full bg-blue-50 dark:bg-blue-950/40 text-blue-600 dark:text-blue-400 self-start sm:self-auto">
										Showing latest
										{{ selectedRole.users?.length || 0 }}
										members
									</span>
								</div>

								<!-- User List Container -->
								<div
									v-if="
										selectedRole.users &&
										selectedRole.users.length > 0
									"
									class="overflow-x-auto -mx-6 sm:mx-0">
									<div
										class="inline-block min-w-full align-middle sm:px-0 px-6">
										<table
											class="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
											<thead>
												<tr>
													<th
														scope="col"
														class="py-3 text-left text-xs font-semibold text-gray-400 dark:text-gray-500 uppercase tracking-wider">
														User
													</th>
													<th
														scope="col"
														class="py-3 px-4 text-left text-xs font-semibold text-gray-400 dark:text-gray-500 uppercase tracking-wider hidden sm:table-cell">
														Email
													</th>
													<th
														scope="col"
														class="py-3 text-right text-xs font-semibold text-gray-400 dark:text-gray-500 uppercase tracking-wider">
														Assigned Date
													</th>
												</tr>
											</thead>
											<tbody
												class="divide-y divide-gray-100 dark:divide-gray-700">
												<tr
													v-for="user in selectedRole.users"
													:key="user.id"
													class="hover:bg-gray-50/50 dark:hover:bg-gray-750/30 transition-colors">
													<!-- User Profile & Name -->
													<td
														class="py-3.5 whitespace-nowrap">
														<div
															class="flex items-center space-x-3">
															<div
																class="size-8 rounded-full bg-blue-100 dark:bg-blue-950/60 flex items-center justify-center font-bold text-xs text-blue-600 dark:text-blue-400 uppercase">
																{{ user.name.charAt(0) }}
															</div>
															<div>
																<p
																	class="text-sm font-semibold text-gray-900 dark:text-gray-200">
																	{{ user.name }}
																</p>
																<!-- Secondary Email string fallback for mobile layout viewports -->
																<p
																	class="text-xs text-gray-400 dark:text-gray-500 sm:hidden mt-0.5">
																	{{ user.email }}
																</p>
															</div>
														</div>
													</td>
													<!-- Email (Hidden on tiny viewports to keep UI clean) -->
													<td
														class="py-3.5 px-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-400 hidden sm:table-cell">
														{{ user.email }}
													</td>
													<!-- Assignment Time Meta -->
													<td
														class="py-3.5 whitespace-nowrap text-sm text-gray-500 dark:text-gray-400 text-right font-medium">
														{{ user.assignedAt }}
													</td>
												</tr>
											</tbody>
										</table>
									</div>
								</div>

								<!-- Fallback Empty State for No Users -->
								<div
									v-else
									class="text-center py-6 border border-dashed border-gray-200 dark:border-gray-700 rounded-lg">
									<UIcon
										name="i-lucide-user-minus"
										class="size-8 mx-auto text-gray-400 dark:text-gray-600 mb-2" />
									<p
										class="text-sm text-gray-500 dark:text-gray-400 font-medium">
										No users currently carry this role
										status.
									</p>
								</div>
							</div>
						</div>
					</div>

					<div
						v-else
						class="flex-1 flex flex-col items-center justify-center text-center p-8">
						<div
							class="p-4 bg-gray-100 dark:bg-gray-800 rounded-full text-gray-400 dark:text-gray-500 mb-4">
							<UIcon
								name="lucide:mouse-pointer-click"
								class="size-12" />
						</div>
						<h3
							class="text-lg font-medium text-gray-700 dark:text-gray-300">
							No Role Selected
						</h3>
						<p
							class="text-sm text-gray-500 dark:text-gray-400 mt-1 max-w-xs">
							Pick a role from the left pane to analyze its
							deep analytics and system permissions.
						</p>
					</div>
				</div>
			</div>
		</UCard>
	</section>
</template>

<script setup lang="ts">
import { type Ref } from "vue";
definePageMeta({ layout: "admin-facing" });
useSeoMeta({ title: "Role Info" });

type RoleType = {
	id: number;
	name: string;
	createdAt: string;
	updatedAt: string;
	userCount: number;
	permissions: Array<string>;
	users: Array<{
		id: number;
		name: string;
		email: string;
		assignedAt: string;
	}>;
};

const roles: Ref<RoleType[]> = ref([
	{
		id: 1,
		name: "Administrator",
		createdAt: "2026-01-15 09:30 AM",
		updatedAt: "2026-01-15 09:45 AM",
		userCount: 3,
		permissions: [
			"all_functions",
			"manage_users",
			"manage_roles",
			"billing_access",
			"view_audit_logs",
			"system_config",
		],
		users: [
			{
				id: 101,
				name: "Alex Rivera",
				email: "alex@company.com",
				assignedAt: "2026-01-15",
			},
			{
				id: 102,
				name: "Sarah Jenkins",
				email: "sarah.j@company.com",
				assignedAt: "2026-02-10",
			},
			{
				id: 103,
				name: "Marcus Chen",
				email: "m.chen@company.com",
				assignedAt: "2026-04-01",
			},
		],
	},
	{
		id: 2,
		name: "User",
		createdAt: "2026-03-22 04:15 PM",
		updatedAt: "2026-03-22 04:30 PM",
		userCount: 52,
		permissions: [
			"create_posts",
			"edit_posts",
			"publish_posts",
			"delete_posts",
			"media_upload",
		],
		users: [
			{
				id: 204,
				name: "Emma Watson",
				email: "emma.w@company.com",
				assignedAt: "2026-03-22",
			},
		],
	},
]);

const selectedRole: Ref<RoleType | null> = ref(null);
const isMobile: Ref<boolean> = ref(false);

// Handle Responsive Window Breakpoint
const checkScreenSize = () => {
	isMobile.value = window.innerWidth < 768;
};

const selectRole = (role: RoleType | null): void => {
	selectedRole.value = role;
};

onMounted(() => {
	checkScreenSize();
	window.addEventListener("resize", checkScreenSize);
});

onUnmounted(() => {
	window.removeEventListener("resize", checkScreenSize);
});
</script>

<style scoped></style>
