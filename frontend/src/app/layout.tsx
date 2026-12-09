
import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  metadataBase: new URL("https://travel-mate-ai-lake.vercel.app"),

  title: {
    default: "TravelMate AI | Thailand Hotel Recommendations",
    template: "%s | TravelMate AI",
  },

  description:
    "Discover beautiful destinations across Thailand and explore personalized hotel recommendations with TravelMate AI. Find your perfect stay in Bangkok, Phuket, Pattaya, Chiang Mai and Krabi.",

  applicationName: "TravelMate AI",

  keywords: [
    "TravelMate AI",
    "Thailand hotels",
    "Thailand hotel recommendations",
    "AI hotel recommendation",
    "Bangkok hotels",
    "Phuket hotels",
    "Pattaya hotels",
    "Chiang Mai hotels",
    "Krabi hotels",
  ],

  openGraph: {
    title: "TravelMate AI | Your Journey, Your Perfect Stay",
    description:
      "Explore Thailand and discover stays that match your travel preferences with AI-powered recommendations.",
    url: "https://travel-mate-ai-lake.vercel.app",
    siteName: "TravelMate AI",
    locale: "en_US",
    type: "website",
  },

  robots: {
    index: true,
    follow: true,
  },
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html
      lang="en"
      className={`${geistSans.variable} ${geistMono.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col">{children}</body>
    </html>
  );
}
