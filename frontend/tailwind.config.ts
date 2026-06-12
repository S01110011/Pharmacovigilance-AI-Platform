import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#17202A",
        panel: "#F7F9FB",
        teal: "#0F766E",
        coral: "#E11D48",
        amber: "#B45309"
      }
    }
  },
  plugins: []
};

export default config;

