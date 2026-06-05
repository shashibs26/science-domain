import { useEffect, useState } from "react";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";

export default function About() {
  const [p, setP] = useState(null);
  useEffect(() => { api.get("/profile").then((r) => setP(r.data)).catch(() => {}); }, []);

  return (
    <div data-testid="about-page" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <SectionHeader
        index={2}
        kicker="About"
        title={<>The shape of an <em className="italic text-[#7F1D1D]">interdisciplinary</em> practice.</>}
        subtitle="Trained across disciplines that don't usually talk to each other — and the work happens in the seams."
        testId="about-header"
      />
      <div className="grid grid-cols-12 gap-10 items-start">
        <div className="col-span-12 lg:col-span-4">
          {p?.portrait_url && (
            <div className="border border-[#D4D4D8] bg-[#EAE8E3] p-3 fade-up">
              <img src={p.portrait_url} alt={p?.name} className="w-full h-[480px] object-cover grayscale-[0.2]" />
              <div className="mt-3 flex items-center justify-between font-mono text-[10px] uppercase tracking-[0.25em] text-[#475569]">
                <span>{p?.name}</span>
                <span className="text-[#7F1D1D]">Portrait</span>
              </div>
            </div>
          )}
          <div className="mt-8 hairline-top pt-6">
            <div className="label-mono mb-2">Affiliation</div>
            <div className="text-base text-[#0F172A]">{p?.affiliation}</div>
            <div className="text-sm text-[#475569]">{p?.location}</div>
          </div>
        </div>
        <div className="col-span-12 lg:col-span-8 prose-academic fade-up fade-up-1">
          <h3 className="font-serif text-3xl lg:text-4xl tracking-tight text-[#0F172A] leading-tight">
            {p?.tagline}
          </h3>
          <p className="mt-6 text-lg leading-[1.85] text-[#475569]">{p?.bio}</p>

          <div className="mt-10 grid grid-cols-2 gap-4">
            {(p?.interests || []).map((i) => (
              <div key={i} className="border-l-2 border-[#0F172A] pl-4 py-1">
                <div className="font-serif text-xl text-[#0F172A]">{i}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
