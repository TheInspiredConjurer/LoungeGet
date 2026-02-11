export default defineAppConfig({
	ui: {
		header: { slots: { container: "max-w-[80%]" } },
		container: { base: "max-w-[80%]" },
		footer: {
			slots: { container: "max-w-full lg:px-0 lg:gap-x-8" },
		},
		breadcrumb: {
			variants: {
				active: {
					true: { link: "text-info" },
					false: { link: "select-none" },
				},
			},
		},
		
	},
});
