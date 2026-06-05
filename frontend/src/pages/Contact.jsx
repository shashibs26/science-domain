import { useEffect, useState } from "react";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";
import { Mail, ArrowUpRight } from "lucide-react";

export default function Contact() {
  const [p, setP] = useState(null);
  useEffect(() => { api.get("/profile").then((r) => setP(r.data)).catch(() => {}); }, []);

  const socials = p?.socials ? Object.entries(p.socials).filter(([, v]) => v) : [];

  return (
    <div data-testid="contact-page" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <SectionHeader
        index={8}
        kicker="Contact"
        title={<>Open to <em className="italic text-[#7F1D1D]">correspondence</em>.</>}
        subtitle="The best way to reach me is email. I read everything and try to reply within a week."
        testId="contact-header"
      />

      <div className="grid grid-cols-12 gap-10 items-start">
        <div className="col-span-12 lg:col-span-7">
          <a
            data-testid="contact-email-card"
            href={`mailto:${p?.email}`}
            className="block border border-[#0F172A] bg-[#EAE8E3] p-8 lift-hover group"
          >
            <div className="flex items-start justify-between">
              <div>
                <div className="label-mono mb-3">Email</div>
                <div className="font-serif text-3xl lg:text-5xl tracking-tight text-[#0F172A] break-all">
                  {p?.email}
                </div>
              </div>
              <Mail size={32} className="text-[#7F1D1D] flex-shrink-0 ml-4 group-hover:scale-110 transition" />
            </div>
            <div className="mt-6 font-mono text-[10px] uppercase tracking-[0.25em] text-[#475569]">
              Tap to compose →
            </div>
          </a>

          <div className="mt-8 grid grid-cols-2 gap-4">
            {socials.map(([k, v]) => (
              <a
                key={k}
                href={v}
                target="_blank"
                rel="noreferrer"
                data-testid={`contact-social-${k}`}
                className="border border-[#D4D4D8] bg-[#F9F8F6] p-5 lift-hover group flex items-center justify-between"
              >
                <span className="font-serif text-xl capitalize text-[#0F172A]">{k.replace("_", " ")}</span>
                <ArrowUpRight size={16} className="text-[#475569] group-hover:text-[#7F1D1D] transition" />
              </a>
            ))}
          </div>
        </div>

        <div className="col-span-12 lg:col-span-5">
          <div className="border-l border-[#0F172A] pl-6">
            <div className="label-mono mb-3">Affiliation</div>
            <div className="font-serif text-2xl text-[#0F172A]">{p?.affiliation}</div>
            <div className="text-sm text-[#475569] mt-1">{p?.location}</div>
          </div>
          <div className="mt-10 border-l border-[#0F172A] pl-6">
            <div className="label-mono mb-3">For</div>
            <ul className="space-y-2 text-base text-[#0F172A]">
              <li>Research collaborations</li>
              <li>Postdoc & student inquiries</li>
              <li>Speaking & invited talks</li>
              <li>Manuscript review requests</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}
