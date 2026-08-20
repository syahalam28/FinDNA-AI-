import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        cimb: {
          red: "#ED1B24",
          "red-hover": "#C4121A",
          "red-active": "#9E0E15",
          "red-glow": "rgba(237, 27, 36, 0.35)",
          "red-subtle": "rgba(237, 27, 36, 0.12)",
        },
        surface: {
          primary: "#0F172A",
          elevated: "#1E293B",
          card: "#182234",
          "card-hover": "#223049",
          accent: "#334155",
          glass: "rgba(24, 34, 52, 0.75)",
        },
        archetype: {
          strategist: "#F59E0B",
          "strategist-glow": "rgba(245, 158, 11, 0.3)",
          preserver: "#3B82F6",
          "preserver-glow": "rgba(59, 130, 246, 0.3)",
          visionary: "#10B981",
          "visionary-glow": "rgba(16, 185, 129, 0.3)",
          builder: "#EC4899",
          "builder-glow": "rgba(236, 72, 153, 0.3)",
          opportunist: "#8B5CF6",
          "opportunist-glow": "rgba(139, 92, 246, 0.3)",
          explorer: "#06B6D4",
          "explorer-glow": "rgba(6, 182, 212, 0.3)",
        },
        status: {
          success: "#10B981",
          warning: "#F59E0B",
          danger: "#EF4444",
          info: "#38BDF8",
        },
      },
      fontFamily: {
        display: ["var(--font-outfit)", "sans-serif"],
        sans: ["var(--font-inter)", "sans-serif"],
        mono: ["var(--font-jetbrains)", "monospace"],
      },
      boxShadow: {
        card: "0 4px 20px -2px rgba(15, 23, 42, 0.6), 0 0 1px 1px rgba(255, 255, 255, 0.05)",
        elevated: "0 12px 36px -4px rgba(0, 0, 0, 0.7), 0 0 1px 1px rgba(255, 255, 255, 0.1)",
        "cimb-glow": "0 0 24px -2px rgba(237, 27, 36, 0.4)",
        "gold-glow": "0 0 24px -2px rgba(245, 158, 11, 0.35)",
        "emerald-glow": "0 0 24px -2px rgba(16, 185, 129, 0.35)",
      },
      borderRadius: {
        lg: "16px",
        xl: "24px",
      },
      animation: {
        "pulse-glow": "pulseGlow 2s cubic-bezier(0.4, 0, 0.6, 1) infinite",
        "fade-in": "fadeIn 0.35s cubic-bezier(0.22, 1, 0.36, 1)",
      },
      keyframes: {
        pulseGlow: {
          "0%, 100%": { opacity: "1", boxShadow: "0 0 24px -2px rgba(237, 27, 36, 0.5)" },
          "50%": { opacity: "0.6", boxShadow: "0 0 12px -2px rgba(237, 27, 36, 0.2)" },
        },
        fadeIn: {
          "0%": { opacity: "0", transform: "translateY(8px)" },
          "100%": { opacity: "1", transform: "translateY(0)" },
        },
      },
    },
  },
  plugins: [],
};

export default config;
