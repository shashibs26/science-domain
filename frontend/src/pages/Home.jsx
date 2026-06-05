import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";
import { ArrowUpRight } from "lucide-react";

export default function Home() {
  const [p, setP] = useState(null);
  const [research, setResearch] = useState([]);
  const [pubs, setPubs] = useState([]);

  useEffect(() => {
    api.get("/profile").then((r) => setP(r.data)).catch(() => {});
    api.get("/research").then((r) => setResearch(r.data)).catch(() => {});
    api.get("/publications").then((r) => setPubs(r.data)).catch(() => {});
  }, []);

  return (
    <div data-testid="home-page">
      {/* HERO */}
      <section className="border-b border-[#D4D4D8]">
        <div className="max-w-[1400px] mx-auto px-6 lg:px-12 pt-16 lg:pt-24 pb-16 lg:pb-24">
          <div className="grid grid-cols-12 gap-8 items-start">
            <div className="col-span-12 lg:col-span-8">
              <div className="flex items-center gap-3 mb-8 fade-up">
                <span className="h-px w-12 bg-[#0F172A]" />
                <span className="font-mono text-[10px] uppercase tracking-[0.3em] text-[#475569]">
                  Folio · MMXXV · Vol. 01
                </span>
              </div>
              <h1
                data-testid="hero-title"
                className="font-serif text-5xl sm:text-6xl lg:text-8xl xl:text-[9rem] leading-[0.95] tracking-tighter text-[#0F172A] fade-up fade-up-1"
              >
                {p?.name?.split(" ").slice(0, -1).join(" ") || "Aria"}
                <br />
                <span className="italic text-[#7F1D1D]">
                  {p?.name?.split(" ").slice(-1)[0] || "Chen"}
                </span>
                <span className="text-[#B45309]">.</span>
              </h1>
              <p className="mt-8 max-w-2xl text-lg lg:text-xl leading-relaxed text-[#475569] fade-up fade-up-2">
                {p?.tagline}
              </p>
              <div className="mt-10 flex flex-wrap gap-3 fade-up fade-up-3">
                <Link to="/research" data-testid="hero-cta-research" className="btn-sharp">
                  Read the research <ArrowUpRight size={14} />
                </Link>
                <Link to="/publications" data-testid="hero-cta-publications" className="btn-sharp-outline">
                  Publications
                </Link>
              </div>
            </div>
            <div className="col-span-12 lg:col-span-4">
              <div className="border border-[#D4D4D8] bg-[#EAE8E3] p-3 fade-up fade-up-2">
                <img
                  src={p?.hero_image_url}
                  alt="Lab abstract"
                  className="w-full h-[360px] lg:h-[440px] object-cover grayscale-[0.2] contrast-[1.05]"
                />
                <div className="mt-3 flex items-center justify-between font-mono text-[10px] uppercase tracking-[0.25em] text-[#475569]">
                  <span>Plate i — Soft Interfaces</span>
                  <span className="text-[#7F1D1D]">Live</span>
                </div>
              </div>
            </div>
          </div>

          {/* Interests strip */}
          <div className="mt-16 lg:mt-24 grid grid-cols-12 gap-6 hairline-top pt-8">
            <div className="col-span-12 md:col-span-3 label-mono">Areas of Inquiry</div>
            <div className="col-span-12 md:col-span-9 flex flex-wrap gap-2">
              {(p?.interests || []).map((i) => (
                <span key={i} className="badge-mono" data-testid={`interest-${i.toLowerCase().replace(/\s+/g, "-")}`}>
                  {i}
                </span>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* FEATURED RESEARCH */}
      <section className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-32">
        <SectionHeader
          index={1}
          kicker="Research / Selected"
          title={<>Built things, and the <em className="italic text-[#7F1D1D]">questions</em> behind them.</>}
          subtitle="A small selection of ongoing and recent work. The full archive lives on the research page."
          testId="featured-research-header"
        />
        <div className="grid grid-cols-1 md:grid-cols-6 gap-6">
          {research.slice(0, 4).map((r, i) => {
            const span =
              r.span === "tall" ? "md:col-span-3 md:row-span-2" :
              r.span === "wide" ? "md:col-span-6" :
              "md:col-span-3";
            return (
              <Link
                key={r.id}
                to="/research"
                data-testid={`featured-research-${i}`}
                className={`group block border border-[#D4D4D8] bg-[#EAE8E3] p-6 lift-hover ${span}`}
              >
                <div className="flex items-center justify-between mb-4">
                  <span className="label-mono">{String(i + 1).padStart(2, "0")} / {r.year}</span>
                  <ArrowUpRight size={16} className="text-[#475569] group-hover:text-[#7F1D1D] transition" />
                </div>
                {r.image_url && (
                  <div className="overflow-hidden border border-[#D4D4D8] mb-5">
                    <img src={r.image_url} alt={r.title} className="w-full h-48 object-cover grayscale-[0.15] group-hover:grayscale-0 transition duration-700" />
                  </div>
                )}
                <h3 className="font-serif text-2xl lg:text-3xl tracking-tight text-[#0F172A] leading-tight">{r.title}</h3>
                <p className="mt-3 text-sm text-[#475569] leading-relaxed">{r.summary}</p>
                <div className="mt-4 flex flex-wrap gap-2">
                  {(r.tags || []).slice(0, 3).map((t) => (
                    <span key={t} className="badge-mono">{t}</span>
                  ))}
                </div>
              </Link>
            );
          })}
        </div>
      </section>

      {/* PUBLICATIONS STRIP */}
      <section className="border-t border-[#D4D4D8] bg-[#EAE8E3]/40">
        <div className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-32">
          <SectionHeader
            index={2}
            kicker="Publications / Recent"
            title={<>Writing, by way of <em className="italic text-[#7F1D1D]">measurement</em>.</>}
            subtitle="Selected peer-reviewed work. The full list — filterable by year and topic — is on the publications page."
            testId="recent-publications-header"
          />
          <ul className="divide-y divide-[#D4D4D8]">
            {pubs.slice(0, 4).map((p, i) => (
              <li key={p.id} data-testid={`recent-pub-${i}`} className="py-6 grid grid-cols-12 gap-4 items-baseline">
                <span className="col-span-2 lg:col-span-1 font-mono text-xs text-[#475569]">{p.year}</span>
                <div className="col-span-10 lg:col-span-8">
                  <div className="font-serif text-xl lg:text-2xl tracking-tight text-[#0F172A] leading-snug">
                    {p.title}
                  </div>
                  <div className="mt-1 text-sm text-[#475569]">{p.authors}</div>
                </div>
                <div className="col-span-12 lg:col-span-3 lg:text-right">
                  <span className="font-mono text-[10px] uppercase tracking-[0.25em] text-[#7F1D1D]">{p.venue}</span>
                </div>
              </li>
            ))}
          </ul>
          <div className="mt-10">
            <Link to="/publications" className="btn-sharp-outline" data-testid="all-publications-cta">
              All publications <ArrowUpRight size={14} />
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
}
