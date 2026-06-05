import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "@/context/AuthContext";
import { toast } from "sonner";

function formatErr(detail) {
  if (!detail) return "Something went wrong";
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail)) return detail.map((e) => e?.msg || JSON.stringify(e)).join(" ");
  return String(detail);
}

export default function Login() {
  const { login } = useAuth();
  const nav = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      await login(email, password);
      toast.success("Welcome back.");
      nav("/admin");
    } catch (err) {
      toast.error(formatErr(err.response?.data?.detail) || "Login failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div data-testid="login-page" className="min-h-[80vh] flex items-center justify-center px-6 py-20">
      <form onSubmit={submit} className="w-full max-w-md border border-[#0F172A] bg-[#F9F8F6] p-10">
        <div className="label-mono mb-2">Editor</div>
        <h1 className="font-serif text-4xl tracking-tight text-[#0F172A] mb-8">Sign in.</h1>

        <label className="label-mono">Email</label>
        <input
          data-testid="login-email"
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
          className="mt-1 w-full bg-transparent border border-[#D4D4D8] focus:border-[#0F172A] outline-none px-3 py-2 font-mono text-sm"
        />

        <label className="label-mono mt-5 block">Password</label>
        <input
          data-testid="login-password"
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
          className="mt-1 w-full bg-transparent border border-[#D4D4D8] focus:border-[#0F172A] outline-none px-3 py-2 font-mono text-sm"
        />

        <button data-testid="login-submit" disabled={loading} className="btn-sharp mt-8 w-full justify-center">
          {loading ? "Authenticating…" : "Sign in"}
        </button>
      </form>
    </div>
  );
}
