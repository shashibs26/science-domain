import { useEffect, useState } from "react";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";

export default function Research() {
  const [items, setItems] = useState([]);
  const [active, setActive] = useState("All");

  useEffect(() => { api.get("/research").then((r) => setItems(r.data)).catch(() => {}); }, []);

  const tags = ["All", ...Array.from(new Set(items.flatMap((i) => i.tags || [])))];
  const filtered = active === "All" ? items : items.filter((i) => (i.tags || []).includes(active));

  return (
    <div data-testid="research-page" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <SectionHeader
        index={3}
        kicker="Research"
        title={<>An <em className="italic text-[#7F1D1D]">archive</em> of ideas in progress.</>}
        subtitle="Projects span devices, models, and the wet-lab in between. Filter by topic to narrow the lens."
        testId="research-header"
      />

      <div className="mb-10 flex flex-wrap gap-2">
        {tags.map((t) => (
          <button
            key={t}
            data-testid={`research-filter-${t.toLowerCase().replace(/\s+/g, "-")}`}
            onClick={() => setActive(t)}
            className={`badge-mono cursor-pointer transition ${
              active === t ? "bg-[#0F172A] text-[#F9F8F6]" : "hover:bg-[#0F172A] hover:text-[#F9F8F6]"
            }`}
          >
            {t}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-6 gap-6">
        {filtered.map((r, i) => {
          const span =
            r.span === "tall" ? "md:col-span-3 md:row-span-2" :
            r.span === "wide" ? "md:col-span-6" :
            "md:col-span-3";
          return (
            <article
              key={r.id}
              data-testid={`research-card-${i}`}
              className={`group border border-[#D4D4D8] bg-[#EAE8E3] p-6 lift-hover ${span}`}
            >
              <div className="flex items-center justify-between mb-4">
                <span className="label-mono">{String(i + 1).padStart(2, "0")} / {r.year}</span>
              </div>
              {r.image_url && (
                <div className="overflow-hidden border border-[#D4D4D8] mb-5">
                  <img
                    src={r.image_url}
                    alt={r.title}
                    className={`w-full ${r.span === "tall" ? "h-[420px]" : "h-56"} object-cover grayscale-[0.15] group-hover:grayscale-0 transition duration-700`}
                  />
                </div>
              )}
              <h3 className="font-serif text-2xl lg:text-3xl tracking-tight text-[#0F172A] leading-tight">
                {r.title}
              </h3>
              <p className="mt-3 text-sm text-[#475569] leading-relaxed">{r.summary}</p>
              {r.description && (
                <p className="mt-3 text-sm text-[#475569] leading-relaxed">{r.description}</p>
              )}
              <div className="mt-5 flex flex-wrap gap-2">
                {(r.tags || []).map((t) => (
                  <span key={t} className="badge-mono">{t}</span>
                ))}
              </div>
            </article>
          );
        })}
      </div>
    </div>
  );
}
