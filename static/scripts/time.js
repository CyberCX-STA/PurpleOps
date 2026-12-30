// Times are stored in UTC; the browser shows and edits them in local time.
// Each date is converted with the offset in force on that date, so DST is respected.

// "YYYY-MM-DDTHH:MM" (or with a space and seconds) in UTC -> local
function utcToLocal(value) {
	value = (value || "").trim()
	if (!value || value == "None") return ""
	const d = new Date(value.replace(" ", "T") + "Z")
	const pad = n => String(n).padStart(2, "0")
	return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`
}

// Local "YYYY-MM-DDTHH:MM" -> UTC
function localToUtc(value) {
	if (!value) return ""
	return new Date(value).toISOString().slice(0, 16)
}
