"use client";

import { useState, useEffect } from "react";
import { useAuth } from "@/context/AuthContext";
import { useRouter } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { Trash2, CheckCircle, Circle, LogOut, Plus, AlertCircle, Loader2, GripVertical } from "lucide-react";
import { ToastContainer } from "@/components/ToastContainer";

interface Todo {
  id: number;
  title: string;
  description: string;
  status: string;
  created_at: string;
  deleting?: boolean; // Flag to indicate if the todo is currently being deleted
}

interface ToastItem {
  id: string;
  message: string;
  type: 'success' | 'error';
}

export default function HomePage() {
  const { token, logout } = useAuth();
  const router = useRouter();
  const [todos, setTodos] = useState<Todo[]>([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [addingTodo, setAddingTodo] = useState(false);
  const [toasts, setToasts] = useState<ToastItem[]>([]);

  // Helper function to add a toast
  const addToast = (message: string, type: 'success' | 'error') => {
    const id = `toast-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
    setToasts(prev => [...prev, { id, message, type }]);
  };

  // Helper function to remove a toast
  const removeToast = (id: string) => {
    setToasts(prev => prev.filter(toast => toast.id !== id));
  };

  useEffect(() => {
    if (!token && !localStorage.getItem("auth_token")) {
      router.push("/login");
      return;
    }
    fetchTodos();
  }, [token]);

  const safeJson = async (res: Response) => {
    const text = await res.text();
    try {
      // Check if the response text looks like plain text error message (not JSON)
      // If it starts with letters and doesn't look like JSON, wrap it in a JSON object
      if (text && text.trim() && !text.trim().startsWith('{') && !text.trim().startsWith('[') &&
          /^[A-Z]/i.test(text.trim())) {
        // It's probably a plain text error message, wrap it in JSON format
        return { detail: text.trim() };
      }
      return JSON.parse(text);
    } catch (e) {
      console.error("Failed to parse JSON:", text);
      // If parsing fails, return a safe object with the original text
      return { detail: text?.trim() || "Invalid server response" };
    }
  };

  const fetchTodos = async () => {
    setError(null);
    try {
      const res = await fetch("/api/todos", {
        headers: {
          Authorization: `Bearer ${token || localStorage.getItem("auth_token")}`,
        },
      });

      if (res.status === 401) {
        logout();
        return;
      }

      const data = await safeJson(res);

      if (!res.ok) {
        throw new Error(data.detail || "Failed to fetch tasks");
      }

      setTodos(data);
    } catch (err: any) {
      // Show error toast
      addToast(err.message, "error");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const addTodo = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!title.trim()) return;
    setError(null);
    setAddingTodo(true);

    try {
      const res = await fetch("/api/todos", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ title: title.trim(), description: description.trim() }),
      });

      const data = await safeJson(res);

      if (!res.ok) {
        throw new Error(data.detail || "Failed to add task");
      }

      // Show success toast
      addToast("Task added successfully", "success");

      setTodos([...todos, data]);
      setTitle("");
      setDescription("");
    } catch (err: any) {
      // Show error toast
      addToast(err.message, "error");
      console.error(err);
    } finally {
      setAddingTodo(false);
    }
  };

  const toggleTodo = async (todo: Todo) => {
    setError(null);
    const newStatus = todo.status === "complete" ? "incomplete" : "complete";
    try {
      const res = await fetch(`/api/todos/${todo.id}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ status: newStatus }),
      });

      const data = await safeJson(res);

      if (!res.ok) {
        throw new Error(data.detail || "Failed to update task");
      }

      // Show success toast based on status change
      const successMessage = newStatus === "complete"
        ? "Task marked as complete"
        : "Task marked as incomplete";
      addToast(successMessage, "success");

      setTodos(todos.map((t) => (t.id === todo.id ? data : t)));
    } catch (err: any) {
      // Show error toast
      addToast(err.message, "error");
      console.error(err);
    }
  };

  const deleteTodo = async (id: number) => {
    setError(null);

    // Set the deleting flag on the specific todo
    setTodos(todos.map(todo =>
      todo.id === id ? { ...todo, deleting: true } : todo
    ));

    try {
      // Ensure we have a valid token
      const authToken = token || localStorage.getItem("auth_token");
      if (!authToken) {
        throw new Error("No authentication token found");
      }

      const res = await fetch(`/api/todos/${id}`, {
        method: "DELETE",
        headers: {
          Authorization: `Bearer ${authToken}`,
        },
      });

      // Log the backend response for debugging
      const responseText = await res.text();
      console.log(`Delete response status: ${res.status}, body:`, responseText);

      if (!res.ok) {
        let errorMessage = "Failed to delete task";

        if (responseText) {
          try {
            const errorData = JSON.parse(responseText);
            if (errorData.detail) {
              errorMessage = errorData.detail;
            }
          } catch (parseErr) {
            console.error("Failed to parse error response:", parseErr);
          }
        }

        // Handle specific error codes
        if (res.status === 401) {
          errorMessage = "Session expired, please login again";
          logout(); // Automatically logout on 401
          return;
        } else if (res.status === 404) {
          errorMessage = "Task not found";
        } else if (res.status === 500) {
          errorMessage = "Server error, try again";
        }

        throw new Error(errorMessage);
      }

      // Show success toast
      addToast("Task deleted successfully", "success");

      // Only update UI after successful deletion (200/204)
      setTodos(todos.filter((t) => t.id !== id));
    } catch (err: any) {
      // Reset the deleting flag if there was an error
      setTodos(todos.map(todo =>
        todo.id === id ? { ...todo, deleting: false } : todo
      ));

      // Show error toast
      addToast(err.message, "error");
      console.error("Delete error:", err);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-900 via-indigo-900 to-cyan-800 flex items-center justify-center">
        <motion.div
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          exit={{ scale: 0 }}
          className="text-white flex flex-col items-center gap-4"
        >
          <Loader2 className="animate-spin text-indigo-400" size={48} />
          <p className="text-lg font-medium">Loading tasks...</p>
        </motion.div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#0F172A] relative overflow-hidden">
      {/* Animated background elements */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-indigo-500/10 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-cyan-500/10 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-indigo-500/5 rounded-full blur-3xl animate-pulse-slow"></div>
      </div>

      <div className="relative z-10 w-full px-4 sm:px-6 md:px-8 py-8">
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="backdrop-blur-xl bg-[rgba(30,41,59,0.7)] border border-white/10 rounded-2xl shadow-2xl p-4 sm:p-6 w-full max-w-2xl mx-auto"
        >
          <div className="flex items-center justify-between mb-6">
            <motion.h1
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              className="text-3xl font-bold bg-gradient-to-r from-indigo-300 to-cyan-300 bg-clip-text text-transparent"
            >
              Evolution of Todo
            </motion.h1>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={logout}
              className="flex items-center gap-2 text-white/80 hover:text-red-400 transition-colors px-4 py-2 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10"
            >
              <LogOut size={18} /> Logout
            </motion.button>
          </div>

          {error && (
            <motion.div
              initial={{ opacity: 0, y: -10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -10 }}
              className="mb-6 p-4 rounded-xl bg-red-500/20 border border-red-400/30 text-red-200 backdrop-blur-sm flex items-center gap-3"
            >
              <AlertCircle size={20} />
              <span className="font-medium">{error}</span>
            </motion.div>
          )}

          <motion.form
            onSubmit={addTodo}
            className="mb-8 rounded-xl bg-[rgba(30,41,59,0.7)] border border-white/10 p-4 sm:p-6 shadow-lg backdrop-blur-sm"
            initial={false}
            animate={{ scale: addingTodo ? 0.98 : 1 }}
            transition={{ duration: 0.2 }}
          >
            <div className="space-y-3 sm:space-y-4">
              <div className="relative">
                <input
                  type="text"
                  placeholder="What needs to be done?"
                  className="w-full rounded-lg border border-white/20 bg-[rgba(30,41,59,0.7)] text-white placeholder:text-white/50 focus:outline-none focus:ring-2 focus:ring-[#6366F1]/50 py-3 px-4 pr-12 backdrop-blur-sm transition-all focus:bg-[rgba(30,41,59,0.8)] hover:border-[#6366F1]/30"
                  value={title}
                  onChange={(e) => setTitle(e.target.value)}
                />
                <GripVertical className="absolute right-3 top-1/2 transform -translate-y-1/2 text-white/40" size={20} />
              </div>

              <input
                type="text"
                placeholder="Description (optional)"
                className="w-full rounded-lg border border-white/20 bg-[rgba(30,41,59,0.7)] text-white placeholder:text-white/50 focus:outline-none focus:ring-2 focus:ring-[#6366F1]/50 py-3 px-4 backdrop-blur-sm transition-all focus:bg-[rgba(30,41,59,0.8)] hover:border-[#6366F1]/30"
                value={description}
                onChange={(e) => setDescription(e.target.value)}
              />

              <motion.button
                type="submit"
                disabled={addingTodo}
                whileHover={!addingTodo ? { scale: 1.02 } : {}}
                whileTap={{ scale: 0.98 }}
                className="w-full flex items-center justify-center gap-2 py-3 px-4 rounded-lg bg-gradient-to-r from-[#6366F1] to-indigo-600 hover:from-[#585aeb] hover:to-indigo-500 text-white font-semibold transition-all backdrop-blur-sm disabled:opacity-50 border border-white/10 hover:shadow-[0_0_20px_rgba(99,102,241,0.3)]"
              >
                {addingTodo ? (
                  <>
                    <Loader2 className="animate-spin" size={20} />
                    Adding...
                  </>
                ) : (
                  <>
                    <Plus size={20} />
                    Add Task
                  </>
                )}
              </motion.button>
            </div>
          </motion.form>
        </motion.div>

        <div className="space-y-3 sm:space-y-4 max-w-2xl w-full mx-auto">
          <AnimatePresence>
            {todos.length === 0 ? (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                className="text-center py-12"
              >
                <div className="bg-[rgba(30,41,59,0.7)] backdrop-blur-md border border-white/10 rounded-2xl p-6 sm:p-8 max-w-sm w-full mx-auto">
                  <div className="w-16 h-16 bg-indigo-500/20 rounded-full flex items-center justify-center mx-auto mb-4">
                    <Plus className="text-indigo-300" size={32} />
                  </div>
                  <h3 className="text-xl font-semibold text-white mb-2">No tasks yet</h3>
                  <p className="text-white/60">Add your first task above to get started</p>
                </div>
              </motion.div>
            ) : (
              todos.map((todo) => (
                <motion.div
                  key={todo.id}
                  layout
                  initial={{ opacity: 0, y: 20, scale: 0.95 }}
                  animate={{ opacity: 1, y: 0, scale: 1 }}
                  exit={{ opacity: 0, y: -20, scale: 0.95 }}
                  transition={{
                    type: "spring",
                    stiffness: 300,
                    damping: 30,
                    layout: { duration: 0.3 }
                  }}
                  className="rounded-xl bg-[rgba(30,41,59,0.7)] backdrop-blur-md border border-white/10 p-5 shadow-lg hover:shadow-xl hover:border-[#6366F1]/30 transition-all group"
                >
                  <div className="flex flex-col sm:flex-row items-start sm:items-start gap-3 sm:gap-4 w-full">
                    <div className="flex items-center gap-3 w-full">
                      <motion.button
                        whileHover={{ scale: 1.1 }}
                        whileTap={{ scale: 0.9 }}
                        onClick={() => toggleTodo(todo)}
                        className="mt-1 flex-shrink-0"
                      >
                        {todo.status === "complete" ? (
                          <motion.div
                            initial={{ scale: 0 }}
                            animate={{ scale: 1 }}
                            className="w-6 h-6 rounded-full bg-gradient-to-r from-green-500 to-emerald-500 flex items-center justify-center"
                          >
                            <CheckCircle className="text-white" size={16} />
                          </motion.div>
                        ) : (
                          <div className="w-6 h-6 rounded-full border-2 border-white/30 group-hover:border-indigo-400 transition-colors" />
                        )}
                      </motion.button>

                      <div className="flex-1 min-w-0">
                        <motion.h3
                          animate={{
                            color: todo.status === "complete" ? "#94a3b8" : "#f8fafc"
                          }}
                          className={`font-semibold text-base sm:text-lg truncate ${
                            todo.status === "complete" ? "line-through text-white/50" : "text-white"
                          }`}
                        >
                          {todo.title}
                        </motion.h3>

                        {todo.description && (
                          <motion.p
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            className="text-white/70 mt-1 text-sm"
                          >
                            {todo.description}
                          </motion.p>
                        )}

                        <p className="text-xs text-white/40 mt-2">
                          {new Date(todo.created_at).toLocaleDateString()} • {new Date(todo.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                        </p>
                      </div>

                      <motion.button
                        whileHover={{ scale: 1.1, rotate: 5 }}
                        whileTap={{ scale: 0.9 }}
                        onClick={() => deleteTodo(todo.id)}
                        className="text-white/50 hover:text-[#EF4444] transition-colors p-1 rounded-md hover:bg-[#EF4444]/10 disabled:opacity-50 disabled:cursor-not-allowed self-start hover:scale-110 hover:rotate-5"
                        disabled={todo.deleting} // Check if this specific todo is currently being deleted
                      >
                        <Trash2 size={18} />
                      </motion.button>
                    </div>
                  </div>
                </motion.div>
              ))
            )}
          </AnimatePresence>
        </div>
      </div>

      {/* Toast Container */}
      <ToastContainer toasts={toasts} removeToast={removeToast} />
    </div>
  );
}