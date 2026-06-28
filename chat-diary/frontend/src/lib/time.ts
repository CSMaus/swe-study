const timeFmt = new Intl.DateTimeFormat("en-US", {
  hour: "2-digit",
  minute: "2-digit",
  hour12: false,
})

const dayFmt = new Intl.DateTimeFormat("en-US", {
  month: "long",
  day: "numeric",
})

export function fmtTime(iso: string) {
  return timeFmt.format(new Date(iso))
}

export function fmtDay(iso: string) {
  return dayFmt.format(new Date(iso))
}

export function fmtEdited(iso: string) {
  const at = new Date(iso)
  const sameDay = at.toDateString() === new Date().toDateString()
  return sameDay ? timeFmt.format(at) : dayFmt.format(at)
}
