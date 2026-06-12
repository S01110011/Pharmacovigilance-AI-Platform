import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Pharmaceutical AI Discovery Platform",
  description: "Operational dashboard for AI-assisted drug discovery and pharmacovigilance"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

