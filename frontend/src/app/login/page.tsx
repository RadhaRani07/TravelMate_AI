
"use client";

import Link from "next/link";
import { useState } from "react";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleLogin(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");

    if (!email.trim() || !password) {
      setError("Please enter your email and password.");
      return;
    }

    setLoading(true);

    try {
      setError(
        "Login service is not connected yet. We will connect the backend next."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="flex min-h-screen items-center justify-center bg-[#faf9f6] px-5 py-12 text-[#20251f]">
      <div className="w-full max-w-md rounded-3xl bg-white p-8 shadow-xl shadow-black/5 sm:p-10">
        <Link href="/" className="text-2xl font-bold tracking-tight">
          TravelMate<span className="text-[#c58b48]"> AI.</span>
        </Link>

        <div className="mt-10">
          <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#b17c42]">
            Welcome back
          </p>

          <h1 className="mt-3 text-3xl font-bold">Log in to your account</h1>

          <p className="mt-3 text-sm leading-6 text-gray-500">
            Sign in to continue your Thailand travel journey.
          </p>
        </div>

        <form onSubmit={handleLogin} className="mt-8 space-y-5">
          <div>
            <label
              htmlFor="email"
              className="mb-2 block text-sm font-semibold"
            >
              Email address
            </label>

            <input
              id="email"
              type="email"
              autoComplete="email"
              required
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              placeholder="Enter your email"
              className="w-full rounded-xl border border-gray-200 px-4 py-3 outline-none transition focus:border-[#c58b48]"
            />
          </div>

          <div>
            <label
              htmlFor="password"
              className="mb-2 block text-sm font-semibold"
            >
              Password
            </label>

            <input
              id="password"
              type="password"
              autoComplete="current-password"
              required
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              placeholder="Enter your password"
              className="w-full rounded-xl border border-gray-200 px-4 py-3 outline-none transition focus:border-[#c58b48]"
            />
          </div>

          {error && (
            <p
              role="alert"
              className="rounded-xl bg-amber-50 p-3 text-sm text-amber-800"
            >
              {error}
            </p>
          )}

          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-xl bg-[#253c32] py-3.5 font-semibold text-white transition hover:bg-[#365747] disabled:opacity-60"
          >
            {loading ? "Please wait..." : "Log in"}
          </button>
        </form>

        <p className="mt-7 text-center text-sm text-gray-500">
          Don't have an account?{" "}
          <Link
            href="/signup"
            className="font-semibold text-[#a8753e] hover:underline"
          >
            Sign up
          </Link>
        </p>

        <Link
          href="/"
          className="mt-6 block text-center text-sm text-gray-400 hover:text-[#253c32]"
        >
          ← Back to homepage
        </Link>
      </div>
    </main>
  );
}
