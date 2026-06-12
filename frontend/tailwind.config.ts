import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#17202a",
        clinical: "#0f766e",
        signal: "#b45309",
        risk: "#b91c1c"
      }
    }
  },
  plugins: []
};

export default config;

