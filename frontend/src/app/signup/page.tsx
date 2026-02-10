"use client";

import { useState } from "react";
import { useAuth } from "@/context/AuthContext";
import Link from "next/link";
import { motion } from "framer-motion";
import { Loader2, AlertCircle, UserPlus, Mail, Lock, Check, UserRoundPlus } from "lucide-react";

export default function SignupPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  // Clear error when user types in email field
  const handleEmailChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setEmail(e.target.value);
    if (error) setError("");
  };
  const { login } = useAuth();

  const safeJson = async (res: Response) => {
    try {
      // Attempt to parse as JSON first
      const text = await res.text();
      if (text.trim()) {
        const parsed = JSON.parse(text);
        return parsed;
      } else {
        // Return empty object for empty response
        return {};
      }
    } catch (e) {
      // If JSON parsing fails, return a safe object with the raw text
      // Check if it's a meaningful plain text error message
      if (res.statusText) {
        return { detail: res.statusText };
      } else {
        // Empty response
        return { detail: "Unknown error occurred" };
      }
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setIsLoading(true);

    try {
      const res = await fetch("/api/auth/signup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email.toLowerCase().trim(), password }),
      });

      const data = await safeJson(res);

      if (!res.ok) {
        if (res.status === 400) {
          // Handle 400 errors gracefully - display user-friendly message
          setError(data.detail || "Validation error occurred");
        } else if (res.status >= 500) {
          // Only throw errors for server-side issues
          console.error('Server Error:', data);
          throw new Error(data.detail || "Server error occurred");
        } else {
          // Handle other status codes
          setError(data.detail || "Signup failed");
        }
      } else if (data.access_token) {
        // Success case
        localStorage.setItem("auth_token", data.access_token);
        login(data.access_token);
      } else {
        throw new Error("Invalid response from server");
      }
    } catch (err: any) {
      setError(err.message || "An unexpected error occurred");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-indigo-900 to-cyan-800 flex items-center justify-center p-4 relative overflow-hidden">
      {/* Animated background elements */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-gradient-to-r from-indigo-500/20 to-purple-500/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-gradient-to-r from-cyan-500/20 to-teal-500/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
      </div>

      <motion.div
        initial={{ opacity: 0, scale: 0.9, y: 20 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="relative z-10 w-full max-w-md mx-auto space-y-8 rounded-3xl bg-white/10 backdrop-blur-xl border border-white/20 p-8 shadow-2xl"
      >
        <div className="text-center">
          <motion.div
            initial={{ scale: 0, rotate: -180 }}
            animate={{ scale: 1, rotate: 0 }}
            transition={{ delay: 0.1, type: "spring", stiffness: 200, damping: 15 }}
            className="mx-auto w-20 h-20 bg-gradient-to-r from-indigo-500 via-purple-500 to-cyan-500 rounded-full flex items-center justify-center mb-6 shadow-xl"
          >
            <UserRoundPlus className="text-white" size={40} />
          </motion.div>
          <motion.h2
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="text-4xl font-bold bg-gradient-to-r from-indigo-300 via-purple-300 to-cyan-300 bg-clip-text text-transparent"
          >
            Create Account
          </motion.h2>
          <motion.p
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="mt-3 text-white/70 text-lg"
          >
            Join our productivity platform
          </motion.p>
        </div>

        {error && (
          <motion.div
            initial={{ opacity: 0, y: -10, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            transition={{ type: "spring", stiffness: 300, damping: 30 }}
            className="flex items-center gap-4 p-4 rounded-2xl bg-red-500/20 border border-red-400/30 text-red-200 backdrop-blur-sm shadow-lg"
          >
            <AlertCircle size={24} />
            <span className="font-medium">{error}</span>
          </motion.div>
        )}

        <motion.form
          className="space-y-6"
          onSubmit={handleSubmit}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4 }}
        >
          <div className="space-y-5">
            <div className="relative">
              <Mail className="absolute left-4 top-1/2 transform -translate-y-1/2 text-white/50" size={24} />
              <input
                id="email"
                name="email"
                type="email"
                required
                className="w-full pl-12 pr-5 py-4 rounded-xl border border-white/30 bg-white/10 text-white placeholder:text-white/50 focus:outline-none focus:ring-2 focus:ring-indigo-400/50 backdrop-blur-sm transition-all focus:bg-white/20 focus:border-indigo-400/50 shadow-lg"
                placeholder="Email address"
                value={email}
                onChange={handleEmailChange}
                disabled={isLoading}
              />
            </div>
            <div className="relative">
              <Lock className="absolute left-4 top-1/2 transform -translate-y-1/2 text-white/50" size={24} />
              <input
                id="password"
                name="password"
                type="password"
                required
                className="w-full pl-12 pr-5 py-4 rounded-xl border border-white/30 bg-white/10 text-white placeholder:text-white/50 focus:outline-none focus:ring-2 focus:ring-indigo-400/50 backdrop-blur-sm transition-all focus:bg-white/20 focus:border-indigo-400/50 shadow-lg"
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                disabled={isLoading}
              />
            </div>
          </div>

          <motion.button
            type="submit"
            disabled={isLoading}
            whileHover={!isLoading ? { scale: 1.02, boxShadow: "0 0 25px rgba(99, 102, 241, 0.4)" } : {}}
            whileTap={{ scale: 0.98 }}
            className="w-full flex items-center justify-center gap-3 py-4 px-6 rounded-xl bg-gradient-to-r from-indigo-500 via-purple-500 to-indigo-600 hover:from-indigo-600 hover:via-purple-600 hover:to-indigo-700 text-white font-semibold transition-all backdrop-blur-sm disabled:opacity-50 border border-white/20 shadow-2xl"
          >
            {isLoading ? (
              <>
                <Loader2 className="animate-spin" size={24} />
                <span>Creating account...</span>
              </>
            ) : (
              <span>Sign Up</span>
            )}
          </motion.button>
        </motion.form>

        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.6 }}
          className="text-center text-base text-white/70"
        >
          Already have an account?{" "}
          <Link href="/login" className="font-medium text-indigo-300 hover:text-purple-300 transition-colors underline">
            Sign in
          </Link>
        </motion.p>
      </motion.div>
    </div>
  );
}