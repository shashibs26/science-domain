import { useEffect, useState } from "react";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";

export default function Lab() {
  const [lab, setLab] = useState(null);
  useEffect(() => { api.get("/lab").then((r) => setLab(r.data)).catch(() => {}); }, []);
  if (!lab) return null;

  return (
    <div data-testid="lab-page" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <SectionHeader
        index={6}
        kicker="Laboratory"
        title={<>The <em className="italic text-[#7F1D1D]">{lab.name}</em>.</>}
        subtitle={lab.location}
        testId="lab-header"
      />

      <div className="grid grid-cols-12 gap-10 items-start">
        <div className="col-span-12 lg:col-span-5">
          {lab.image_url && (
            <div className="border border-[#D4D4D8] bg-[#EAE8E3] p-3">
              <img src={lab.image_url} alt={lab.name} className="w-full h-[440px] object-cover grayscale-[0.2]" />
              <div className="mt-3 flex items-center justify-between font-mono text-[10px] uppercase tracking-[0.25em] text-[#475569]">
                <span>Plate ii — Workspace</span>
                <span className="text-[#7F1D1D]">{lab.name}</span>
              </div>
            </div>
          )}
        </div>
        <div className="col-span-12 lg:col-span-7">
          <p className="text-lg leading-[1.85] text-[#475569]">{lab.description}</p>

          <div className="mt-10">
            <div className="label-mono mb-3">Equipment & Capabilities</div>
            <ul className="border-t border-[#0F172A]">
              {(lab.equipment || []).map((e, i) => (
                <li key={i} className="border-b border-[#D4D4D8] py-3 grid grid-cols-12 gap-4">
                  <span className="col-span-1 font-mono text-xs text-[#475569]">
                    {String(i + 1).padStart(2, "0")}
                  </span>
                  <span className="col-span-11 text-[#0F172A]">{e}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>

      <section className="mt-20">
        <div className="grid grid-cols-12 gap-6 mb-6 items-baseline">
          <div className="col-span-12 md:col-span-3 label-mono">Members</div>
          <div className="col-span-12 md:col-span-9 hairline-bottom" />
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {(lab.members || []).map((m, i) => (
            <div key={i} data-testid={`lab-member-${i}`} className="border border-[#D4D4D8] bg-[#EAE8E3] p-5 lift-hover">
              {m.image_url && (
                <img src={m.image_url} alt={m.name} className="w-full h-48 object-cover border border-[#D4D4D8] mb-4 grayscale-[0.25]" />
              )}
              <div className="label-mono mb-2">{m.role}</div>
              <h3 className="font-serif text-2xl tracking-tight text-[#0F172A] leading-tight">{m.name}</h3>
              {m.bio && <p className="mt-2 text-sm text-[#475569] leading-relaxed">{m.bio}</p>}
            </div>
          ))}
        </div>
      </section>

      {(lab.collaborators || []).length > 0 && (
        <section className="mt-16">
          <div className="grid grid-cols-12 gap-6 mb-6 items-baseline">
            <div className="col-span-12 md:col-span-3 label-mono">Collaborators</div>
            <div className="col-span-12 md:col-span-9 hairline-bottom" />
          </div>
          <div className="flex flex-wrap gap-2">
            {lab.collaborators.map((c) => <span key={c} className="badge-mono">{c}</span>)}
          </div>
        </section>
      )}
    </div>
  );
}
