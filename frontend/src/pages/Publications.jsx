import { useEffect, useMemo, useState } from "react";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { ExternalLink } from "lucide-react";

export default function Publications() {
  const [items, setItems] = useState([]);
  const [year, setYear] = useState("all");
  const [topic, setTopic] = useState("all");

  useEffect(() => { api.get("/publications").then((r) => setItems(r.data)).catch(() => {}); }, []);

  const years = useMemo(() => Array.from(new Set(items.map((i) => i.year))).sort((a, b) => b - a), [items]);
  const topics = useMemo(() => Array.from(new Set(items.map((i) => i.topic).filter(Boolean))), [items]);
  const filtered = items.filter((i) =>
    (year === "all" || String(i.year) === year) && (topic === "all" || i.topic === topic)
  );

  return (
    <div data-testid="publications-page" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <SectionHeader
        index={4}
        kicker="Publications"
        title={<>An <em className="italic text-[#7F1D1D]">index</em>, chronological.</>}
        subtitle="Filter by year and topic. Each entry links to the publisher, DOI, or PDF where available."
        testId="publications-header"
      />

      <div className="mb-8 grid grid-cols-1 md:grid-cols-12 gap-4 items-end">
        <div className="md:col-span-3">
          <div className="label-mono mb-2">Year</div>
          <Select value={year} onValueChange={setYear}>
            <SelectTrigger data-testid="pub-filter-year" className="rounded-none border-[#0F172A]">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All years</SelectItem>
              {years.map((y) => <SelectItem key={y} value={String(y)}>{y}</SelectItem>)}
            </SelectContent>
          </Select>
        </div>
        <div className="md:col-span-3">
          <div className="label-mono mb-2">Topic</div>
          <Select value={topic} onValueChange={setTopic}>
            <SelectTrigger data-testid="pub-filter-topic" className="rounded-none border-[#0F172A]">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All topics</SelectItem>
              {topics.map((t) => <SelectItem key={t} value={t}>{t}</SelectItem>)}
            </SelectContent>
          </Select>
        </div>
        <div className="md:col-span-6 md:text-right font-mono text-[10px] uppercase tracking-[0.25em] text-[#475569]">
          Showing {filtered.length} of {items.length}
        </div>
      </div>

      <div className="border-t border-[#0F172A]">
        {filtered.map((p, i) => (
          <article
            key={p.id}
            data-testid={`publication-${i}`}
            className="border-b border-[#D4D4D8] py-7 grid grid-cols-12 gap-4 items-start hover:bg-[#EAE8E3]/40 transition"
          >
            <div className="col-span-2 md:col-span-1 font-mono text-sm text-[#475569]">{p.year}</div>
            <div className="col-span-10 md:col-span-8">
              <h3 className="font-serif text-2xl lg:text-3xl tracking-tight text-[#0F172A] leading-snug">
                {p.title}
              </h3>
              <div className="mt-2 text-sm text-[#475569]">{p.authors}</div>
              <div className="mt-1 italic text-sm text-[#0F172A]">{p.venue}</div>
              {p.topic && <span className="mt-3 inline-block badge-mono">{p.topic}</span>}
            </div>
            <div className="col-span-12 md:col-span-3 md:text-right flex md:justify-end gap-3 flex-wrap">
              {p.doi && (
                <a href={p.link || `https://doi.org/${p.doi}`} target="_blank" rel="noreferrer"
                   data-testid={`pub-doi-${i}`}
                   className="font-mono text-[10px] uppercase tracking-[0.25em] link-underline inline-flex items-center gap-1">
                  DOI <ExternalLink size={12} />
                </a>
              )}
              {p.pdf_url && (
                <a href={p.pdf_url} target="_blank" rel="noreferrer"
                   data-testid={`pub-pdf-${i}`}
                   className="font-mono text-[10px] uppercase tracking-[0.25em] link-underline inline-flex items-center gap-1">
                  PDF <ExternalLink size={12} />
                </a>
              )}
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}
