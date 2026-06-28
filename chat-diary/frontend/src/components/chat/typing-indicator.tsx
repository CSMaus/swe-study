export function TypingIndicator() {
  return (
    <div className="flex items-start">
      <div className="bg-card flex items-center gap-1 rounded-2xl rounded-bl-md border px-4 py-3">
        {[0, 1, 2].map((i) => (
          <span
            key={i}
            className="bg-muted-foreground size-1.5 animate-bounce rounded-full"
            style={{ animationDelay: `${i * 150}ms` }}
          />
        ))}
      </div>
    </div>
  )
}
