import { Link, NavLink, useLocation } from "react-router-dom";
import { useEffect, useState } from "react";
import api from "@/lib/api";

const links = [
  { to: "/", label: "Index" },
  { to: "/about", label: "About" },
  { to: "/research", label: "Research" },
  { to: "/publications", label: "Publications" },
  { to: "/cv", label: "CV" },
  { to: "/lab", label: "Lab" },
  { to: "/journal", label: "Journal" },
  { to: "/contact", label: "Contact" },
];

export default function Nav() {
  const [open, setOpen] = useState(false);
  const [name, setName] = useState("");
  const loc = useLocation();
  useEffect(() => { setOpen(false); }, [loc.pathname]);
  useEffect(() => {
    api.get("/profile").then(({ data }) => {
      const last = (data?.name || "").split(" ").slice(-1).join(" ");
      setName(last || data?.name || "");
    }).catch(() => {});
  }, []);

  return (
    <header
      data-testid="site-nav"
      className="sticky top-0 z-40 backdrop-blur-xl bg-[#F9F8F6]/80 border-b border-[#D4D4D8]/70"
    >
      <div className="max-w-[1400px] mx-auto px-6 lg:px-12 flex items-center justify-between h-16">
        <Link to="/" data-testid="nav-logo" className="flex items-center gap-3 group">
          <span className="font-mono text-[10px] uppercase tracking-[0.3em] text-[#475569]">
            01 /
          </span>
          <span className="font-serif text-xl tracking-tight text-[#0F172A]">
            {name || "Portfolio"}
          </span>
        </Link>
        <nav className="hidden lg:flex items-center gap-8">
          {links.map((l, i) => (
            <NavLink
              key={l.to}
              to={l.to}
              data-testid={`nav-link-${l.label.toLowerCase()}`}
              end={l.to === "/"}
              className={({ isActive }) =>
                `font-mono text-[11px] uppercase tracking-[0.2em] transition-colors ${
                  isActive ? "text-[#0F172A]" : "text-[#475569] hover:text-[#0F172A]"
                }`
              }
            >
              <span className="text-[#B45309] mr-1.5">{String(i + 2).padStart(2, "0")}</span>
              {l.label}
            </NavLink>
          ))}
        </nav>
        <button
          data-testid="nav-mobile-toggle"
          className="lg:hidden font-mono text-[11px] uppercase tracking-[0.2em] border border-[#0F172A] px-3 py-1.5"
          onClick={() => setOpen((v) => !v)}
        >
          {open ? "Close" : "Menu"}
        </button>
      </div>
      {open && (
        <div className="lg:hidden border-t border-[#D4D4D8]/70 bg-[#F9F8F6]">
          <div className="px-6 py-4 flex flex-col gap-3">
            {links.map((l) => (
              <NavLink
                key={l.to}
                to={l.to}
                data-testid={`nav-link-mobile-${l.label.toLowerCase()}`}
                end={l.to === "/"}
                className="font-mono text-xs uppercase tracking-[0.2em] py-1.5"
              >
                {l.label}
              </NavLink>
            ))}
          </div>
        </div>
      )}
    </header>
  );
}
