export function formatDateTime(timestamp: string) {
  if (!timestamp) return "-";

  const date=new Date(timestamp);

  if (isNaN(date.getTime())) return "-";

  return new Intl.DateTimeFormat("en-GB", {
    day: "2-digit",
    month: "2-digit",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    hour12: true
  }).format(date).replace(",", "");
}