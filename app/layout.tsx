import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Mobile UX Optimization Case Study",
  description:
    "A full-stack product case study for improving mobile app navigation, discovery, checkout, and retention."
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
