import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import api from "@/lib/api";
import SectionHeader from "@/components/SectionHeader";
import { ArrowLeft } from "lucide-react";

export function Journal() {
  const [posts, setPosts] = useState([]);
  useEffect(() => { api.get("/posts").then((r) => setPosts(r.data)).catch(() => {}); }, []);

  return (
    <div data-testid="journal-page" className="max-w-[1400px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <SectionHeader
        index={7}
        kicker="Journal & News"
        title={<>Notes from the <em className="italic text-[#7F1D1D]">bench</em>.</>}
        subtitle="Lab updates, paper announcements, and short essays on work in progress."
        testId="journal-header"
      />
      <div className="space-y-12">
        {posts.map((p, i) => (
          <Link
            key={p.id}
            to={`/journal/${p.slug}`}
            data-testid={`journal-post-${i}`}
            className="block group"
          >
            <article className="grid grid-cols-12 gap-6 hairline-bottom pb-12">
              <div className="col-span-12 md:col-span-2 font-mono text-xs text-[#475569]">
                {p.published_at?.slice(0, 10)}
              </div>
              <div className="col-span-12 md:col-span-7">
                <h3 className="font-serif text-3xl lg:text-4xl tracking-tight text-[#0F172A] leading-tight group-hover:text-[#7F1D1D] transition">
                  {p.title}
                </h3>
                {p.excerpt && <p className="mt-3 text-[#475569] leading-relaxed">{p.excerpt}</p>}
                <div className="mt-4 flex flex-wrap gap-2">
                  {(p.tags || []).map((t) => <span key={t} className="badge-mono">{t}</span>)}
                </div>
              </div>
              <div className="col-span-12 md:col-span-3">
                {p.cover_url && (
                  <img src={p.cover_url} alt={p.title} className="w-full h-40 object-cover border border-[#D4D4D8] grayscale-[0.2] group-hover:grayscale-0 transition duration-700" />
                )}
              </div>
            </article>
          </Link>
        ))}
      </div>
    </div>
  );
}

export function JournalPost() {
  const { slug } = useParams();
  const [post, setPost] = useState(null);
  useEffect(() => { api.get(`/posts/${slug}`).then((r) => setPost(r.data)).catch(() => {}); }, [slug]);
  if (!post) return null;

  return (
    <div data-testid="journal-post-page" className="max-w-[900px] mx-auto px-6 lg:px-12 py-20 lg:py-28">
      <Link to="/journal" className="inline-flex items-center gap-2 font-mono text-[10px] uppercase tracking-[0.25em] link-underline mb-10">
        <ArrowLeft size={12} /> Back to Journal
      </Link>
      <div className="label-mono mb-4">{post.published_at?.slice(0, 10)}</div>
      <h1 className="font-serif text-4xl lg:text-6xl tracking-tighter text-[#0F172A] leading-[1.05]">
        {post.title}
      </h1>
      {post.cover_url && (
        <img src={post.cover_url} alt={post.title} className="w-full h-[420px] object-cover border border-[#D4D4D8] my-10" />
      )}
      <div className="prose-academic">
        <p className="text-lg leading-[1.9] text-[#475569] whitespace-pre-wrap">{post.body}</p>
      </div>
      <div className="mt-10 flex flex-wrap gap-2">
        {(post.tags || []).map((t) => <span key={t} className="badge-mono">{t}</span>)}
      </div>
    </div>
  );
}
