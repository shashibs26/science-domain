import { useEffect, useState } from "react";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";

const CATS = [
  { key: "education", label: "Education" },
  { key: "experience", label: "Experience" },
  { key: "award", label: "Awards & Grants" },
  { key: "skill", label: "Skills" },
];

export default function CV() {
  const [items, setItems] = useState([]);
  useEffect(() => { api.get("/cv").then((r) => setItems(r.data)).catch(() => {}); }, []);
  const byCat = (k) => items.filter((i) => i.category === k);

  return (
    <div data-testid="cv-page" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <SectionHeader
        index={5}
        kicker="Curriculum Vitae"
        title={<>A <em className="italic text-[#7F1D1D]">timeline</em> — abbreviated.</>}
        subtitle="The condensed version. A full PDF is available on request."
        testId="cv-header"
      />

      <div className="space-y-16">
        {CATS.map((c) => {
          const list = byCat(c.key);
          if (!list.length) return null;
          return (
            <section key={c.key} data-testid={`cv-section-${c.key}`}>
              <div className="grid grid-cols-12 gap-6 mb-6 items-baseline">
                <div className="col-span-12 md:col-span-3 label-mono">{c.label}</div>
                <div className="col-span-12 md:col-span-9 hairline-bottom" />
              </div>
              <div className="space-y-5">
                {list.map((e, i) => (
                  <div key={e.id || i} className="grid grid-cols-12 gap-6 items-baseline">
                    <div className="col-span-12 md:col-span-3 font-mono text-xs text-[#475569]">
                      {e.start_year ? `${e.start_year}${e.end_year ? `–${e.end_year}` : "–present"}` : ""}
                    </div>
                    <div className="col-span-12 md:col-span-9">
                      <div className="font-serif text-xl lg:text-2xl text-[#0F172A] leading-snug">
                        {e.title}
                      </div>
                      {(e.organization || e.location) && (
                        <div className="mt-1 text-sm text-[#475569]">
                          {[e.organization, e.location].filter(Boolean).join(" · ")}
                        </div>
                      )}
                      {e.description && <div className="mt-1 text-sm text-[#475569]">{e.description}</div>}
                    </div>
                  </div>
                ))}
              </div>
            </section>
          );
        })}
      </div>
    </div>
  );
}
