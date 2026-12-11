// https://nuxt.com/docs/api/configuration/nuxt-config
import type {NuxtPage} from '@nuxt/schema'
export default defineNuxtConfig({
	compatibilityDate: "2025-07-15",
	devtools: { enabled: true },
	css: ["~/assets/css/main.css"],
	modules: [
		"@nuxt/eslint",
		"@nuxt/image",
		"@nuxt/ui",
		"@vueuse/nuxt",
		"@pinia/nuxt",
	],
	app: {
		head: {
			htmlAttrs: { lang: "en", dir: "ltr" },
			meta: [
				{ charset: "utf-8" },
				{
					name: "viewport",
					content: "width=device-width, initial-scale=1",
				},
				{
					name: "format-detection",
					content: "telephone=no",
				},
				{ name: "theme-color", content: "#0F172A" },

				{
					name: "googlebot",
					content:
						"index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1",
				},
				{ name: "robots", content: "index,follow" },
			],

			link: [
				{
					rel: "icon",
					type: "image/x-icon",
					href: "/favicon.ico",
				},
				{
					rel: "icon",
					type: "image/png",
					sizes: "32x32",
					href: "/favicon-32x32.png",
				},

				// {
				// 	rel: "apple-touch-icon",
				// 	sizes: "180x180",
				// 	href: "/apple-touch-icon.png",
				// },

				{ rel: "manifest", href: "/site.webmanifest" },

				{
					rel: "preconnect",
					href: "https://fonts.googleapis.com",
				},
				{
					rel: "preconnect",
					href: "https://fonts.gstatic.com",
					crossorigin: "",
				},
			],

			// script: [
			// 	{
			// 		src: "https://www.googletagmanager.com/gtag/js?id=G-XXXX",
			// 		async: true,
			// 	},
			// ],
		},
	},
	hooks: {
		'pages:extend'(pages:NuxtPage[]) {
			// add a route
			pages.push({
				name: 'admin-airport-add',
				path: '/admin/airports/add-airport',
				file: '~/pages/(admin)/admin/airports/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-airport-edit',
				path: '/admin/airports/:id',
				file: '~/pages/(admin)/admin/airports/add-or-edit.vue',
				meta: {addMode: false, editMode: true}
			})
			pages.push({
				name: 'admin-terminals-add',
				path: '/admin/terminals/add-terminal',
				file: '~/pages/(admin)/admin/terminals/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-terminals-edit',
				path: '/admin/terminals/:id',
				file: '~/pages/(admin)/admin/terminals/add-or-edit.vue',
				meta: {addMode: false, editMode: true}
			})
			pages.push({
				name: 'admin-lounges-add',
				path: '/admin/lounges/add-lounge',
				file: '~/pages/(admin)/admin/lounges/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-lounges-edit',
				path: '/admin/lounges/:id',
				file: '~/pages/(admin)/admin/lounges/add-or-edit.vue',
				meta: {addMode: false, editMode: true}
			})
			pages.push({
				name: 'admin-amenities-add',
				path: '/admin/amenities/add-amenity',
				file: '~/pages/(admin)/admin/amenities/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-amenities-edit',
				path: '/admin/amenities/:id',
				file: '~/pages/(admin)/admin/amenities/add-or-edit.vue',
				meta: {addMode: false, editMode: true}
			})
			pages.push({
				name: 'admin-blogs-add',
				path: '/admin/blogs/add-blog',
				file: '~/pages/(admin)/admin/blogs/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-blogs-edit',
				path: '/admin/blogs/:id',
				file: '~/pages/(admin)/admin/blogs/add-or-edit.vue',
				meta: {addMode: false, editMode: true}
			})
			pages.push({
				name: 'admin-reference-country-add',
				path: '/admin/reference/countries/add',
				file: '~/pages/(admin)/admin/reference/countries/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-reference-country-edit',
				path: '/admin/reference/countries/:countryId',
				file: '~/pages/(admin)/admin/reference/countries/add-or-edit.vue',
				meta: {addMode: false, editMode: true},
			})
			pages.push({
				name: 'admin-reference-subdivision-add',
				path: '/admin/reference/subdivisions/add',
				file: '~/pages/(admin)/admin/reference/subdivisions/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-reference-subdivision-edit',
				path: '/admin/reference/subdivisions/:subdivisionId',
				file: '~/pages/(admin)/admin/reference/subdivisions/add-or-edit.vue',
				meta: {addMode: false, editMode: true},
			})
			pages.push({
				name: 'admin-reference-city-add',
				path: '/admin/reference/cities/add',
				file: '~/pages/(admin)/admin/reference/cities/add-or-edit.vue',
				meta: {addMode: true, editMode: false}
			})
			pages.push({
				name: 'admin-reference-city-edit',
				path: '/admin/reference/cities/:subdivisionId',
				file: '~/pages/(admin)/admin/reference/cities/add-or-edit.vue',
				meta: {addMode: false, editMode: true},
			})
		}
	},
	vite: {
		optimizeDeps: {
			include: [
				"@nuxt/ui > prosemirror-gapcursor",
				"@nuxt/ui > prosemirror-model",
				"@nuxt/ui > prosemirror-state",
				"@nuxt/ui > prosemirror-transform",
				"@nuxt/ui > prosemirror-view",
				"@tanstack/vue-table",
				"@vue/devtools-core",
				"@vue/devtools-kit",
				"chart.js",
				"vue-chartjs",
				"zod",
			],
		},
	},
	

	routeRules: {
		"/admin": { redirect: "/admin/dashboard/" },
		"/profile/**": { ssr: false },
		"/admin/**": { ssr: false },
	},
	runtimeConfig: { public: { apiBase: "", mediaBase: "", DEFAULT_DEBOUNCE_TIMER: 3000 } },
	spaLoadingTemplate: "components/skeletons/loading.html",
});
