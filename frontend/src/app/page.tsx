"use client";

import { useState, useEffect } from "react";
import { useAuth } from "@/context/AuthContext";
import { useRouter } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { Trash2, CheckCircle, Circle, LogOut, Plus, AlertCircle, Loader2, GripVertical, MessageSquare } from "lucide-react";
import { ToastContainer } from "@/components/ToastContainer";
import ChatbotComponent from "@/components/ChatbotComponent";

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
      // Attempt to parse as JSON first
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
      if (text && text.trim()) {
        return { message: text.trim() };
      } else {
        // Empty response
        return {};
      }
    }
  };

  const fetchTodos = async () => {
    setError(null);
    try {
      const authToken = token || localStorage.getItem("auth_token");
      if (!authToken) {
        throw new Error("No authentication token found");
      }
      
      const res = await fetch("/api/todos", {
        headers: {
          Authorization: `Bearer ${authToken}`,
        },
      });

      if (res.status === 401) {
        logout();
        return;
      }

      const text = await res.text();
      let data;
      try {
        data = text ? JSON.parse(text) : [];
      } catch (e) {
        throw new Error('Invalid JSON response from server');
      }

      if (!res.ok) {
        console.error('Backend Error:', data);
        throw new Error(data.detail || data.message || 'API Error');
      }

      // Ensure data is an array
      if (!Array.isArray(data)) {
        console.warn('Expected array from server, got:', data);
        setTodos([]);
      } else {
        setTodos(data);
      }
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
      const authToken = token || localStorage.getItem("auth_token");
      if (!authToken) {
        throw new Error("No authentication token found");
      }
      
      const res = await fetch("/api/todos", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${authToken}`,
        },
        body: JSON.stringify({ title: title.trim(), description: description.trim() }),
      });

      if (res.status === 401) {
        logout();
        return;
      }

      const data = await safeJson(res);

      if (!res.ok) {
        console.error('Backend Error:', data);
        throw new Error(data.detail || data.message || 'API Error');
      }

      // POST returns a single object, not an array
      setTodos([...todos, data]);

      // Show success toast
      addToast("Task added successfully", "success");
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
      const authToken = token || localStorage.getItem("auth_token");
      if (!authToken) {
        throw new Error("No authentication token found");
      }
      
      const res = await fetch(`/api/todos/${todo.id}`, {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${authToken}`,
        },
        body: JSON.stringify({ status: newStatus }),
      });

      if (res.status === 401) {
        logout();
        return;
      }

      const data = await safeJson(res);

      if (!res.ok) {
        console.error('Backend Error:', data);
        throw new Error(data.detail || data.message || 'API Error');
      }

      // PUT returns a single object, not an array
      setTodos(todos.map((t) => (t.id === todo.id ? data : t)));

      // Show success toast based on status change
      const successMessage = newStatus === "complete"
        ? "Task marked as complete"
        : "Task marked as incomplete";
      addToast(successMessage, "success");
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

      if (res.status === 401) {
        logout();
        return;
      }

      // Log the backend response for debugging
      const responseText = await res.text();
      console.log(`Delete response status: ${res.status}, body:`, responseText);

      if (!res.ok) {
        let errorMessage = "Failed to delete task";

        if (responseText) {
          try {
            const errorData = JSON.parse(responseText);
            errorMessage = errorData.detail || errorData.message || "Failed to delete task";
          } catch (parseErr) {
            // If JSON parsing fails, use the plain text response
            errorMessage = responseText.trim() || "Failed to delete task";
          }
        }

        // Handle specific error codes
        if (res.status === 404) {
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
      <div className="min-h-screen bg-gradient-to-br from-slate-900 via-indigo-900 to-cyan-800 flex items-center justify-center p-4 relative overflow-hidden">
        {/* Animated background elements */}
        <div className="absolute inset-0 overflow-hidden">
          <div className="absolute -top-40 -right-40 w-80 h-80 bg-gradient-to-r from-indigo-500/20 to-purple-500/20 rounded-full blur-3xl animate-pulse"></div>
          <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-gradient-to-r from-cyan-500/20 to-teal-500/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        </div>

        <motion.div
          initial={{ scale: 0, rotate: -180 }}
          animate={{ scale: 1, rotate: 0 }}
          exit={{ scale: 0, rotate: 180 }}
          transition={{
            type: "spring",
            stiffness: 200,
            damping: 15,
            duration: 0.5
          }}
          className="relative z-10 text-white flex flex-col items-center gap-6"
        >
          <div className="w-20 h-20 bg-gradient-to-r from-indigo-500 via-purple-500 to-cyan-500 rounded-full flex items-center justify-center shadow-2xl">
            <Loader2 className="animate-spin text-white" size={40} />
          </div>
          <div className="text-center">
            <h2 className="text-2xl font-bold bg-gradient-to-r from-indigo-300 via-purple-300 to-cyan-300 bg-clip-text text-transparent mb-2">
              Loading Tasks
            </h2>
            <p className="text-white/70">Preparing your productivity workspace...</p>
          </div>
        </motion.div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-indigo-900 to-cyan-800 relative overflow-hidden">
      {/* Animated background elements */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-gradient-to-r from-indigo-500/20 to-purple-500/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-gradient-to-r from-cyan-500/20 to-teal-500/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-gradient-to-r from-indigo-500/10 to-purple-500/10 rounded-full blur-3xl animate-pulse-slow"></div>
      </div>

      <div className="relative z-10 w-full px-4 sm:px-6 md:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 max-w-6xl w-full mx-auto">
          {/* Left column - Tasks */}
          <div>
            <motion.div
              initial={{ opacity: 0, y: -20, scale: 0.95 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              transition={{ duration: 0.5 }}
              className="backdrop-blur-xl bg-white/10 border border-white/20 rounded-3xl shadow-2xl p-6 sm:p-8"
            >
              <div className="flex items-center justify-between mb-8">
                <motion.h1
                  initial={{ opacity: 0, x: -20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.2 }}
                  className="text-4xl font-bold bg-gradient-to-r from-indigo-300 via-purple-300 to-cyan-300 bg-clip-text text-transparent"
                >
                  Evolution of Todo
                </motion.h1>
                <motion.button
                  whileHover={{ scale: 1.05, boxShadow: "0 0 20px rgba(239, 68, 68, 0.3)" }}
                  whileTap={{ scale: 0.95 }}
                  onClick={logout}
                  className="flex items-center gap-2 text-white/90 hover:text-red-400 transition-all px-5 py-3 rounded-xl bg-white/10 hover:bg-white/20 border border-white/20 backdrop-blur-sm shadow-lg"
                >
                  <LogOut size={20} /> Logout
                </motion.button>
              </div>

              {error && (
                <motion.div
                  initial={{ opacity: 0, y: -10, scale: 0.95 }}
                  animate={{ opacity: 1, y: 0, scale: 1 }}
                  exit={{ opacity: 0, y: -10, scale: 0.95 }}
                  transition={{ type: "spring", stiffness: 300, damping: 30 }}
                  className="mb-6 p-4 rounded-xl bg-red-500/20 border border-red-400/30 text-red-200 backdrop-blur-sm flex items-center gap-3 shadow-lg"
                >
                  <AlertCircle size={24} />
                  <span className="font-medium">{error}</span>
                </motion.div>
              )}

              <motion.form
                onSubmit={addTodo}
                className="mb-8 rounded-2xl bg-white/10 border border-white/20 p-6 shadow-xl backdrop-blur-md"
                initial={false}
                animate={{ scale: addingTodo ? 0.98 : 1 }}
                transition={{ duration: 0.2 }}
              >
                <div className="space-y-4 sm:space-y-5">
                  <div className="relative">
                    <input
                      id="task-title"
                      name="task-title"
                      type="text"
                      placeholder="What needs to be done?"
                      className="w-full rounded-xl border border-white/30 bg-white/10 text-white placeholder:text-white/50 focus:outline-none focus:ring-2 focus:ring-indigo-400/50 py-4 px-5 pr-14 backdrop-blur-sm transition-all focus:bg-white/20 focus:border-indigo-400/50 shadow-lg"
                      value={title}
                      onChange={(e) => setTitle(e.target.value)}
                      disabled={addingTodo}
                    />
                    <GripVertical className="absolute right-4 top-1/2 transform -translate-y-1/2 text-white/40" size={24} />
                  </div>

                  <input
                    id="task-description"
                    name="task-description"
                    type="text"
                    placeholder="Description (optional)"
                    className="w-full rounded-xl border border-white/30 bg-white/10 text-white placeholder:text-white/50 focus:outline-none focus:ring-2 focus:ring-indigo-400/50 py-4 px-5 backdrop-blur-sm transition-all focus:bg-white/20 focus:border-indigo-400/50 shadow-lg"
                    value={description}
                    onChange={(e) => setDescription(e.target.value)}
                    disabled={addingTodo}
                  />

                  <motion.button
                    type="submit"
                    disabled={addingTodo}
                    whileHover={!addingTodo ? { scale: 1.02, boxShadow: "0 0 25px rgba(99, 102, 241, 0.4)" } : {}}
                    whileTap={{ scale: 0.98 }}
                    className="w-full flex items-center justify-center gap-2 py-4 px-6 rounded-xl bg-gradient-to-r from-indigo-500 via-purple-500 to-indigo-600 hover:from-indigo-600 hover:via-purple-600 hover:to-indigo-700 text-white font-semibold transition-all backdrop-blur-sm disabled:opacity-50 border border-white/20 shadow-2xl hover:shadow-[0_0_30px_rgba(99,102,241,0.5)]"
                  >
                    {addingTodo ? (
                      <>
                        <Loader2 className="animate-spin" size={24} />
                        <span>Adding Task...</span>
                      </>
                    ) : (
                      <>
                        <Plus size={24} />
                        <span>Add New Task</span>
                      </>
                    )}
                  </motion.button>
                </div>
              </motion.form>
            </motion.div>

            <div className="space-y-4 sm:space-y-5">
              <AnimatePresence>
                {todos.length === 0 ? (
                  <motion.div
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: 0.3 }}
                    className="text-center py-16"
                  >
                    <div className="bg-white/10 backdrop-blur-md border border-white/20 rounded-3xl p-8 sm:p-12 max-w-sm w-full mx-auto shadow-2xl">
                      <div className="w-20 h-20 bg-gradient-to-r from-indigo-500/30 to-purple-500/30 rounded-full flex items-center justify-center mx-auto mb-6 shadow-lg">
                        <Plus className="text-indigo-300" size={40} />
                      </div>
                      <h3 className="text-2xl font-semibold text-white mb-3">No tasks yet</h3>
                      <p className="text-white/70 text-lg">Add your first task to get started on your journey to productivity!</p>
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
                      className="rounded-2xl bg-white/10 backdrop-blur-md border border-white/20 p-6 shadow-xl hover:shadow-2xl hover:border-indigo-400/30 transition-all group"
                    >
                      <div className="flex flex-col sm:flex-row items-start sm:items-start gap-4 w-full">
                        <div className="flex items-center gap-4 w-full">
                          <motion.button
                            whileHover={{ scale: 1.1 }}
                            whileTap={{ scale: 0.9 }}
                            onClick={() => toggleTodo(todo)}
                            className="mt-1 flex-shrink-0"
                            disabled={todo.deleting}
                          >
                            {todo.status === "complete" ? (
                              <motion.div
                                initial={{ scale: 0 }}
                                animate={{ scale: 1 }}
                                whileHover={{ scale: 1.1 }}
                                className="w-8 h-8 rounded-full bg-gradient-to-r from-green-500 via-emerald-500 to-green-600 flex items-center justify-center shadow-lg"
                              >
                                <CheckCircle className="text-white" size={20} />
                              </motion.div>
                            ) : (
                              <motion.div
                                whileHover={{ scale: 1.1 }}
                                className="w-8 h-8 rounded-full border-2 border-white/40 group-hover:border-indigo-400 transition-colors bg-white/5"
                              />
                            )}
                          </motion.button>

                          <div className="flex-1 min-w-0">
                            <motion.h3
                              animate={{
                                color: todo.status === "complete" ? "#94a3b8" : "#f8fafc"
                              }}
                              className={`font-bold text-lg sm:text-xl truncate ${
                                todo.status === "complete" ? "line-through text-white/50" : "text-white"
                              }`}
                            >
                              {todo.title}
                            </motion.h3>

                            {todo.description && (
                              <motion.p
                                initial={{ opacity: 0 }}
                                animate={{ opacity: 1 }}
                                className="text-white/80 mt-2 text-base"
                              >
                                {todo.description}
                              </motion.p>
                            )}

                            <div className="flex items-center justify-between mt-3">
                              <p className="text-sm text-white/50">
                                {new Date(todo.created_at).toLocaleDateString()} • {new Date(todo.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                              </p>
                              {todo.status === "complete" && (
                                <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-500/20 text-green-300 border border-green-500/30">
                                  Completed
                                </span>
                              )}
                            </div>
                          </div>

                          <motion.button
                            whileHover={{ scale: 1.2, rotate: 5, backgroundColor: "rgba(239, 68, 68, 0.2)" }}
                            whileTap={{ scale: 0.9 }}
                            onClick={() => deleteTodo(todo.id)}
                            className="text-white/60 hover:text-red-400 transition-all p-2 rounded-lg hover:bg-red-500/10 disabled:opacity-40 disabled:cursor-not-allowed self-start backdrop-blur-sm border border-transparent hover:border-red-500/30"
                            disabled={todo.deleting} // Check if this specific todo is currently being deleted
                          >
                            {todo.deleting ? (
                              <Loader2 className="animate-spin" size={20} />
                            ) : (
                              <Trash2 size={20} />
                            )}
                          </motion.button>
                        </div>
                      </div>
                    </motion.div>
                  ))
                )}
              </AnimatePresence>
            </div>
          </div>

          {/* Right column - Chatbot */}
          <div>
            <motion.div
              initial={{ opacity: 0, y: -20, scale: 0.95 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              transition={{ duration: 0.5, delay: 0.1 }}
              className="backdrop-blur-xl bg-white/10 border border-white/20 rounded-3xl shadow-2xl p-6 sm:p-8 h-full"
            >
              <div className="flex items-center gap-3 mb-6">
                <MessageSquare className="text-indigo-300" size={28} />
                <h2 className="text-2xl font-bold bg-gradient-to-r from-indigo-300 via-purple-300 to-cyan-300 bg-clip-text text-transparent">
                  AI Assistant
                </h2>
              </div>
              <p className="text-white/70 mb-6">Ask me to help manage your tasks!</p>

              <ChatbotComponent />
            </motion.div>
          </div>
        </div>
      </div>

      {/* Toast Container */}
      <ToastContainer toasts={toasts} removeToast={removeToast} />
    </div>
  );
}