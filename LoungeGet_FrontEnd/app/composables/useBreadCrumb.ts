export interface BreadcrumbItem {
	label: string;
	to?: string;
	active?: boolean;
}

export const useBreadcrumbs=() => {
	const route=useRoute();

	const breadcrumbs=computed<BreadcrumbItem[]>(() => {
		const pathSegments=route.path
			.split("/")
			.filter((s): s is string => Boolean(s));

		const items: BreadcrumbItem[]=[];
		let currentPath="";

		for (let i=0; i<pathSegments.length; i++) {
			const segment=pathSegments[i];

			currentPath+=`/${segment}`;
			let breadCrumbObject: BreadcrumbItem={
				label: formatLabel(segment),
				to: currentPath,
				active: (i===(pathSegments.length)-1),
			}
			if (segment==='reference') {
				delete breadCrumbObject.to;
			}
			items.push(breadCrumbObject);

		}

		return items;
	});

	return {breadcrumbs};
};

function formatLabel(segment: any) {
	if (segment==='auditlogs') {
		return segment.replace(segment, "Audit Logs")
	}
	else {
		return segment.replace(/\b\w/g, (c: string) =>
			c.toUpperCase(),
		);
	}
}
