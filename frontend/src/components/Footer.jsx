import { Link } from "react-router-dom";
import { useEffect, useState } from "react";
import api from "@/lib/api";

export default function Footer() {
  const [profile, setProfile] = useState(null);
  useEffect(() => { api.get("/profile").then(({ data }) => setProfile(data)).catch(() => {}); }, []);

  return (
    <footer data-testid="site-footer" className="mt-32 border-t border-[#D4D4D8] bg-[#EAE8E3]">
      <div className="max-w-[1400px] mx-auto px-6 lg:px-12 py-16 grid grid-cols-1 md:grid-cols-4 gap-10">
        <div className="md:col-span-2">
          <div className="label-mono mb-3">Correspondence</div>
          <div className="font-serif text-3xl lg:text-4xl tracking-tight text-[#0F172A] leading-tight">
            {profile?.name || "Dr. Aria Chen"}
          </div>
          <div className="mt-2 text-sm text-[#475569]">
            {profile?.affiliation} · {profile?.location}
          </div>
          {profile?.email && (
            <a
              data-testid="footer-email"
              href={`mailto:${profile.email}`}
              className="mt-4 inline-block font-mono text-xs uppercase tracking-[0.2em] link-underline"
            >
              {profile.email}
            </a>
          )}
        </div>

        <div>
          <div className="label-mono mb-3">Sitemap</div>
          <ul className="space-y-2 text-sm">
            {["About", "Research", "Publications", "CV", "Lab", "Journal", "Contact"].map((l) => (
              <li key={l}>
                <Link to={`/${l.toLowerCase()}`} className="link-underline">{l}</Link>
              </li>
            ))}
          </ul>
        </div>

        <div>
          <div className="label-mono mb-3">Elsewhere</div>
          <ul className="space-y-2 text-sm">
            {profile?.socials && Object.entries(profile.socials).filter(([, v]) => v).map(([k, v]) => (
              <li key={k}>
                <a href={v} target="_blank" rel="noreferrer" className="link-underline capitalize">
                  {k.replace("_", " ")}
                </a>
              </li>
            ))}
          </ul>
        </div>
      </div>

      <div className="border-t border-[#D4D4D8]/70">
        <div className="max-w-[1400px] mx-auto px-6 lg:px-12 py-6 flex flex-col md:flex-row justify-between items-start md:items-center gap-2">
          <div className="font-mono text-[10px] uppercase tracking-[0.3em] text-[#475569]">
            © {new Date().getFullYear()} — Designed in the open.
          </div>
          <Link
            to="/admin"
            data-testid="footer-admin-link"
            className="font-mono text-[10px] uppercase tracking-[0.3em] text-[#475569] hover:text-[#7F1D1D]"
          >
            Editor
          </Link>
        </div>
      </div>
    </footer>
  );
}
