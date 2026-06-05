import { useEffect, useState } from "react";
import { Navigate } from "react-router-dom";
import api from "@/lib/api";
import { useAuth } from "@/context/AuthContext";
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs";
import { toast } from "sonner";
import { Plus, Save, Trash2, LogOut } from "lucide-react";

const inp = "w-full bg-transparent border border-[#D4D4D8] focus:border-[#0F172A] outline-none px-3 py-2 font-mono text-sm";
const lbl = "label-mono block mb-1";

function ProfileEditor() {
  const [p, setP] = useState(null);
  useEffect(() => { api.get("/profile").then((r) => setP(r.data)); }, []);
  if (!p) return null;
  const upd = (k, v) => setP({ ...p, [k]: v });
  const updSocial = (k, v) => setP({ ...p, socials: { ...p.socials, [k]: v } });
  const save = async () => {
    try {
      await api.put("/profile", p);
      toast.success("Profile saved");
    } catch (e) { toast.error("Save failed"); }
  };
  return (
    <div className="space-y-5">
      {["name", "title", "tagline", "affiliation", "location", "email", "portrait_url", "hero_image_url"].map((k) => (
        <div key={k}>
          <label className={lbl}>{k.replace("_", " ")}</label>
          <input className={inp} data-testid={`profile-${k}`} value={p[k] || ""} onChange={(e) => upd(k, e.target.value)} />
        </div>
      ))}
      <div>
        <label className={lbl}>Bio</label>
        <textarea className={`${inp} min-h-[160px]`} data-testid="profile-bio" value={p.bio || ""} onChange={(e) => upd("bio", e.target.value)} />
      </div>
      <div>
        <label className={lbl}>Interests (comma-separated)</label>
        <input className={inp} data-testid="profile-interests" value={(p.interests || []).join(", ")} onChange={(e) => upd("interests", e.target.value.split(",").map((s) => s.trim()).filter(Boolean))} />
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {["google_scholar", "orcid", "github", "linkedin", "twitter"].map((k) => (
          <div key={k}>
            <label className={lbl}>{k.replace("_", " ")}</label>
            <input className={inp} value={p.socials?.[k] || ""} onChange={(e) => updSocial(k, e.target.value)} />
          </div>
        ))}
      </div>
      <button onClick={save} data-testid="profile-save" className="btn-sharp"><Save size={14} /> Save Profile</button>
    </div>
  );
}

function ListEditor({ resource, fields, defaults, testKey, sortKey }) {
  const [items, setItems] = useState([]);
  const reload = () => api.get(`/${resource}`).then((r) => setItems(r.data));
  useEffect(() => { reload(); }, [resource]);

  const upd = (id, k, v) => setItems(items.map((it) => (it.id === id ? { ...it, [k]: v } : it)));
  const save = async (it) => {
    try {
      await api.put(`/${resource}/${it.id}`, it);
      toast.success("Saved"); reload();
    } catch { toast.error("Save failed"); }
  };
  const del = async (id) => {
    if (!window.confirm("Delete this entry?")) return;
    await api.delete(`/${resource}/${id}`);
    toast.success("Deleted"); reload();
  };
  const add = async () => {
    try {
      await api.post(`/${resource}`, defaults);
      toast.success("Created"); reload();
    } catch { toast.error("Create failed"); }
  };

  const sorted = sortKey ? [...items].sort((a, b) => (b[sortKey] || 0) - (a[sortKey] || 0)) : items;

  return (
    <div>
      <button onClick={add} data-testid={`${testKey}-add`} className="btn-sharp mb-6"><Plus size={14} /> Add</button>
      <div className="space-y-6">
        {sorted.map((it) => (
          <div key={it.id} data-testid={`${testKey}-item-${it.id}`} className="border border-[#D4D4D8] bg-[#EAE8E3] p-5">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {fields.map((f) => (
                <div key={f.key} className={f.full ? "md:col-span-2" : ""}>
                  <label className={lbl}>{f.label}</label>
                  {f.type === "textarea" ? (
                    <textarea className={`${inp} min-h-[100px]`} value={it[f.key] || ""} onChange={(e) => upd(it.id, f.key, e.target.value)} />
                  ) : f.type === "array" ? (
                    <input className={inp} value={(it[f.key] || []).join(", ")} onChange={(e) => upd(it.id, f.key, e.target.value.split(",").map((s) => s.trim()).filter(Boolean))} />
                  ) : f.type === "number" ? (
                    <input type="number" className={inp} value={it[f.key] ?? ""} onChange={(e) => upd(it.id, f.key, e.target.value ? parseInt(e.target.value) : null)} />
                  ) : f.type === "select" ? (
                    <select className={inp} value={it[f.key] || ""} onChange={(e) => upd(it.id, f.key, e.target.value)}>
                      {f.options.map((o) => <option key={o} value={o}>{o}</option>)}
                    </select>
                  ) : (
                    <input className={inp} value={it[f.key] || ""} onChange={(e) => upd(it.id, f.key, e.target.value)} />
                  )}
                </div>
              ))}
            </div>
            <div className="mt-4 flex gap-2">
              <button onClick={() => save(it)} className="btn-sharp"><Save size={14} /> Save</button>
              <button onClick={() => del(it.id)} className="btn-sharp-outline"><Trash2 size={14} /> Delete</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

function LabEditor() {
  const [l, setL] = useState(null);
  useEffect(() => { api.get("/lab").then((r) => setL(r.data)); }, []);
  if (!l) return null;
  const upd = (k, v) => setL({ ...l, [k]: v });
  const updMember = (i, k, v) => {
    const m = [...l.members]; m[i] = { ...m[i], [k]: v }; setL({ ...l, members: m });
  };
  const addMember = () => setL({ ...l, members: [...(l.members || []), { name: "", role: "", bio: "", image_url: "" }] });
  const delMember = (i) => setL({ ...l, members: l.members.filter((_, idx) => idx !== i) });
  const save = async () => {
    try { await api.put("/lab", l); toast.success("Lab saved"); }
    catch { toast.error("Save failed"); }
  };
  return (
    <div className="space-y-5">
      {["name", "description", "location", "image_url"].map((k) => (
        <div key={k}>
          <label className={lbl}>{k.replace("_", " ")}</label>
          {k === "description"
            ? <textarea className={`${inp} min-h-[120px]`} value={l[k] || ""} onChange={(e) => upd(k, e.target.value)} />
            : <input className={inp} value={l[k] || ""} onChange={(e) => upd(k, e.target.value)} />}
        </div>
      ))}
      <div>
        <label className={lbl}>Equipment (one per line)</label>
        <textarea className={`${inp} min-h-[120px]`} value={(l.equipment || []).join("\n")} onChange={(e) => upd("equipment", e.target.value.split("\n").filter(Boolean))} />
      </div>
      <div>
        <label className={lbl}>Collaborators (comma-separated)</label>
        <input className={inp} value={(l.collaborators || []).join(", ")} onChange={(e) => upd("collaborators", e.target.value.split(",").map((s) => s.trim()).filter(Boolean))} />
      </div>

      <div className="hairline-top pt-5">
        <div className="flex items-center justify-between mb-3">
          <div className="label-mono">Members</div>
          <button onClick={addMember} className="btn-sharp-outline"><Plus size={14} /> Add member</button>
        </div>
        <div className="space-y-4">
          {(l.members || []).map((m, i) => (
            <div key={i} className="border border-[#D4D4D8] bg-[#EAE8E3] p-4 grid grid-cols-1 md:grid-cols-2 gap-3">
              <input className={inp} placeholder="Name" value={m.name} onChange={(e) => updMember(i, "name", e.target.value)} />
              <input className={inp} placeholder="Role" value={m.role} onChange={(e) => updMember(i, "role", e.target.value)} />
              <input className={inp + " md:col-span-2"} placeholder="Image URL" value={m.image_url || ""} onChange={(e) => updMember(i, "image_url", e.target.value)} />
              <textarea className={`${inp} md:col-span-2 min-h-[60px]`} placeholder="Bio" value={m.bio || ""} onChange={(e) => updMember(i, "bio", e.target.value)} />
              <button onClick={() => delMember(i)} className="btn-sharp-outline w-fit"><Trash2 size={14} /> Remove</button>
            </div>
          ))}
        </div>
      </div>

      <button onClick={save} data-testid="lab-save" className="btn-sharp"><Save size={14} /> Save Lab</button>
    </div>
  );
}

export default function AdminDashboard() {
  const { user, logout } = useAuth();
  if (user === undefined) return null;
  if (!user) return <Navigate to="/admin/login" replace />;

  return (
    <div data-testid="admin-dashboard" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-12 lg:py-20">
      <div className="flex items-center justify-between mb-10">
        <div>
          <div className="label-mono">Editor</div>
          <h1 className="font-serif text-4xl lg:text-5xl tracking-tight text-[#0F172A]">Manage content.</h1>
        </div>
        <button onClick={logout} data-testid="admin-logout" className="btn-sharp-outline">
          <LogOut size={14} /> Logout
        </button>
      </div>

      <Tabs defaultValue="profile">
        <TabsList className="rounded-none bg-[#EAE8E3] border border-[#D4D4D8] p-0 flex flex-wrap h-auto">
          {["profile", "research", "publications", "cv", "lab", "posts"].map((t) => (
            <TabsTrigger
              key={t}
              value={t}
              data-testid={`admin-tab-${t}`}
              className="rounded-none data-[state=active]:bg-[#0F172A] data-[state=active]:text-[#F9F8F6] font-mono text-[11px] uppercase tracking-[0.2em] px-5 py-3"
            >
              {t}
            </TabsTrigger>
          ))}
        </TabsList>

        <TabsContent value="profile" className="mt-8"><ProfileEditor /></TabsContent>

        <TabsContent value="research" className="mt-8">
          <ListEditor
            resource="research"
            testKey="research"
            sortKey="year"
            defaults={{ title: "New Project", summary: "", description: "", tags: [], image_url: "", year: new Date().getFullYear(), span: "default" }}
            fields={[
              { key: "title", label: "Title", full: true },
              { key: "year", label: "Year", type: "number" },
              { key: "span", label: "Span", type: "select", options: ["default", "tall", "wide"] },
              { key: "summary", label: "Summary", full: true },
              { key: "description", label: "Description", type: "textarea", full: true },
              { key: "tags", label: "Tags (comma-separated)", type: "array", full: true },
              { key: "image_url", label: "Image URL", full: true },
            ]}
          />
        </TabsContent>

        <TabsContent value="publications" className="mt-8">
          <ListEditor
            resource="publications"
            testKey="publications"
            sortKey="year"
            defaults={{ title: "New Publication", authors: "", venue: "", year: new Date().getFullYear(), topic: "", doi: "", pdf_url: "", link: "" }}
            fields={[
              { key: "title", label: "Title", full: true },
              { key: "authors", label: "Authors", full: true },
              { key: "venue", label: "Venue" },
              { key: "year", label: "Year", type: "number" },
              { key: "topic", label: "Topic" },
              { key: "doi", label: "DOI" },
              { key: "link", label: "Link" },
              { key: "pdf_url", label: "PDF URL" },
            ]}
          />
        </TabsContent>

        <TabsContent value="cv" className="mt-8">
          <ListEditor
            resource="cv"
            testKey="cv"
            defaults={{ category: "experience", title: "New Entry", organization: "", location: "", start_year: null, end_year: null, description: "" }}
            fields={[
              { key: "category", label: "Category", type: "select", options: ["education", "experience", "award", "skill"] },
              { key: "title", label: "Title" },
              { key: "organization", label: "Organization" },
              { key: "location", label: "Location" },
              { key: "start_year", label: "Start year", type: "number" },
              { key: "end_year", label: "End year", type: "number" },
              { key: "description", label: "Description", type: "textarea", full: true },
            ]}
          />
        </TabsContent>

        <TabsContent value="lab" className="mt-8"><LabEditor /></TabsContent>

        <TabsContent value="posts" className="mt-8">
          <ListEditor
            resource="posts"
            testKey="posts"
            defaults={{ title: "New Post", slug: `post-${Date.now()}`, excerpt: "", body: "", cover_url: "", tags: [], published_at: new Date().toISOString() }}
            fields={[
              { key: "title", label: "Title", full: true },
              { key: "slug", label: "Slug" },
              { key: "published_at", label: "Published (ISO)" },
              { key: "excerpt", label: "Excerpt", full: true },
              { key: "body", label: "Body", type: "textarea", full: true },
              { key: "cover_url", label: "Cover URL", full: true },
              { key: "tags", label: "Tags (comma-separated)", type: "array", full: true },
            ]}
          />
        </TabsContent>
      </Tabs>
    </div>
  );
}
