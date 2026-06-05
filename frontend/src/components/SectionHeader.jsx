export default function SectionHeader({ index, kicker, title, subtitle, testId }) {
  return (
    <div data-testid={testId} className="mb-12 lg:mb-16 grid grid-cols-12 gap-6 items-end">
      <div className="col-span-12 md:col-span-2">
        <div className="font-mono text-[10px] uppercase tracking-[0.3em] text-[#B45309]">
          {String(index).padStart(2, "0")} /
        </div>
        <div className="font-mono text-[10px] uppercase tracking-[0.3em] text-[#475569] mt-1">
          {kicker}
        </div>
      </div>
      <div className="col-span-12 md:col-span-7">
        <h2 className="font-serif text-3xl sm:text-4xl lg:text-5xl tracking-tight text-[#0F172A] leading-[1.05]">
          {title}
        </h2>
      </div>
      <div className="col-span-12 md:col-span-3 text-sm text-[#475569] leading-relaxed">
        {subtitle}
      </div>
    </div>
  );
}
