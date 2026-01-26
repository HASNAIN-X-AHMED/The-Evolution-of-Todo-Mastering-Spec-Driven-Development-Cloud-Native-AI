import { motion, AnimatePresence } from "framer-motion";
import { CheckCircle, AlertCircle, X } from "lucide-react";
import { useEffect } from "react";

interface ToastProps {
  id: string;
  message: string;
  type: 'success' | 'error';
  onClose: (id: string) => void;
}

export const Toast = ({ id, message, type, onClose }: ToastProps) => {
  useEffect(() => {
    const timer = setTimeout(() => {
      onClose(id);
    }, 5000);

    return () => clearTimeout(timer);
  }, [id, onClose]);

  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 0, y: 50, scale: 0.3 }}
        animate={{ opacity: 1, y: 0, scale: 1 }}
        exit={{ opacity: 0, x: 100, scale: 0.5 }}
        className={`fixed bottom-4 right-4 z-50 flex items-center gap-3 p-4 rounded-xl backdrop-blur-xl border shadow-2xl max-w-sm ${
          type === 'success'
            ? 'bg-[rgba(30,41,59,0.9)] border-[#22C55E]/30 text-[#22C55E]'
            : 'bg-[rgba(30,41,59,0.9)] border-[#EF4444]/30 text-[#EF4444]'
        }`}
      >
        {type === 'success' ? (
          <CheckCircle size={20} />
        ) : (
          <AlertCircle size={20} />
        )}
        <span className="flex-1">{message}</span>
        <button
          onClick={() => onClose(id)}
          className="hover:opacity-70 transition-opacity"
        >
          <X size={16} />
        </button>
      </motion.div>
    </AnimatePresence>
  );
};