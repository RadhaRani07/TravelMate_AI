
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";

const destinations = [
  {
    name: "Bangkok",
    country: "Thailand",
    hotels: "120+ stays",
    slug: "bangkok",
    image:
      "https://images.unsplash.com/photo-1508009603885-50cf7c579365?auto=format&fit=crop&w=900&q=85",
  },
  {
    name: "Phuket",
    country: "Thailand",
    hotels: "95+ stays",
    slug: "phuket",
    image:
      "https://images.unsplash.com/photo-1530789253388-582c481c54b0?auto=format&fit=crop&w=900&q=85",
  },
  {
    name: "Pattaya",
    country: "Thailand",
    hotels: "80+ stays",
    slug: "pattaya",
    image:
      "https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=900&q=85",
  },
  {
    name: "Chiang Mai",
    country: "Thailand",
    hotels: "65+ stays",
    slug: "chiang-mai",
    image:
      "https://images.unsplash.com/photo-1513415564515-763d91423bdd?auto=format&fit=crop&w=900&q=85",
  },
];

const hotels = [
  {
    id: "riverside-grand",
    name: "The Riverside Grand Hotel",
    location: "Bangkok, Thailand",
    price: "฿3,500",
    rating: "4.9",
    type: "Luxury stay",
    image:
      "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=900&q=85",
  },
  {
    id: "tropical-paradise",
    name: "Tropical Paradise Resort",
    location: "Phuket, Thailand",
    price: "฿4,200",
    rating: "4.8",
    type: "Beach resort",
    image:
      "https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=900&q=85",
  },
  {
    id: "mountain-view",
    name: "Mountain View Retreat",
    location: "Chiang Mai, Thailand",
    price: "฿2,800",
    rating: "4.7",
    type: "Nature escape",
    image:
      "https://images.unsplash.com/photo-1445019980597-93fa8acb246c?auto=format&fit=crop&w=900&q=85",
  },
];

export default function Home() {
  const router = useRouter();
  const [selectedDestination, setSelectedDestination] = useState("");

  function handleExploreStays() {
    if (selectedDestination) {
      router.push(`/destinations/${selectedDestination}`);
    } else {
      router.push("/destinations");
    }
  }

  return (
    <main className="min-h-screen bg-[#faf9f6] text-[#20251f]">
      {/* Navigation */}
      <header className="sticky top-0 z-50 border-b border-black/5 bg-white/95 backdrop-blur">
        <nav className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <Link href="/" className="text-2xl font-bold tracking-tight">
            TravelMate<span className="text-[#c58b48]"> AI.</span>
          </Link>

          <div className="hidden items-center gap-9 text-sm font-medium text-gray-600 md:flex">
            <a href="#destinations" className="transition hover:text-[#c58b48]">
              Destinations
            </a>
            <a href="#hotels" className="transition hover:text-[#c58b48]">
              Explore Hotels
            </a>
            <a href="#about" className="transition hover:text-[#c58b48]">
              About Us
            </a>
          </div>

          <div className="flex items-center gap-3">
            <Link
              href="/login"
              className="hidden rounded-full px-4 py-2 text-sm font-semibold transition hover:bg-gray-100 sm:block"
            >
              Log in
            </Link>

            <Link
              href="/signup"
              className="rounded-full bg-[#253c32] px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-[#365747]"
            >
              Sign up
            </Link>
          </div>
        </nav>
      </header>

      {/* Hero */}
      <section className="relative overflow-hidden bg-[#253c32]">
        <div
          className="absolute inset-0 bg-cover bg-center opacity-35"
          style={{
            backgroundImage:
              "url('https://images.unsplash.com/photo-1528181304800-259b08848526?auto=format&fit=crop&w=2000&q=90')",
          }}
        />

        <div className="absolute inset-0 bg-gradient-to-r from-[#172a23]/95 via-[#172a23]/70 to-transparent" />

        <div className="relative mx-auto max-w-7xl px-6 py-28 md:py-36">
          <div className="max-w-3xl">
            <span className="mb-6 inline-block rounded-full border border-white/30 bg-white/10 px-4 py-2 text-xs font-semibold uppercase tracking-[0.2em] text-[#f0c995]">
              Discover Thailand with AI
            </span>

            <h1 className="text-5xl font-bold leading-tight tracking-tight text-white md:text-7xl">
              Your journey.
              <br />
              Your perfect stay.
            </h1>

            <p className="mt-6 max-w-xl text-base leading-8 text-white/80 md:text-lg">
              Discover beautiful places and find stays that match your
              preferences. Let AI help you plan a more personal travel
              experience.
            </p>

            <a
              href="#destinations"
              className="mt-9 inline-flex rounded-full bg-[#d6a66b] px-8 py-4 font-semibold text-[#20251f] transition hover:bg-[#e7bd8a]"
            >
              Explore Thailand <span className="ml-2">→</span>
            </a>
          </div>
        </div>
      </section>

      {/* Search Panel */}
      <section className="relative z-10 mx-auto -mt-10 max-w-6xl px-5">
        <div className="grid gap-4 rounded-2xl bg-white p-6 shadow-xl shadow-black/10 md:grid-cols-4 md:items-end md:p-8">
          <div>
            <label
              htmlFor="destination"
              className="mb-2 block text-xs font-bold uppercase tracking-wider text-gray-500"
            >
              Destination
            </label>

            <select
              id="destination"
              value={selectedDestination}
              onChange={(event) => setSelectedDestination(event.target.value)}
              className="w-full rounded-lg border border-gray-200 bg-white px-3 py-3 text-sm outline-none focus:border-[#c58b48]"
            >
              <option value="">Where to?</option>
              <option value="bangkok">Bangkok</option>
              <option value="phuket">Phuket</option>
              <option value="pattaya">Pattaya</option>
              <option value="chiang-mai">Chiang Mai</option>
              <option value="krabi">Krabi</option>
            </select>
          </div>

          <div>
            <label
              htmlFor="checkin"
              className="mb-2 block text-xs font-bold uppercase tracking-wider text-gray-500"
            >
              Check-in
            </label>

            <input
              id="checkin"
              type="date"
              className="w-full rounded-lg border border-gray-200 px-3 py-3 text-sm outline-none focus:border-[#c58b48]"
            />
          </div>

          <div>
            <label
              htmlFor="guests"
              className="mb-2 block text-xs font-bold uppercase tracking-wider text-gray-500"
            >
              Guests
            </label>

            <select
              id="guests"
              className="w-full rounded-lg border border-gray-200 bg-white px-3 py-3 text-sm outline-none focus:border-[#c58b48]"
            >
              <option>2 Adults</option>
              <option>1 Adult</option>
              <option>3 Adults</option>
              <option>4 Adults</option>
              <option>Family</option>
            </select>
          </div>

          <button
            type="button"
            onClick={handleExploreStays}
            className="rounded-lg bg-[#253c32] px-6 py-3.5 text-center text-sm font-bold text-white transition hover:bg-[#365747]"
          >
            Explore Stays →
          </button>
        </div>
      </section>

      {/* Destinations */}
      <section id="destinations" className="mx-auto max-w-7xl px-6 py-24">
        <div className="mb-10 flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
          <div>
            <p className="mb-3 text-xs font-bold uppercase tracking-[0.2em] text-[#b17c42]">
              Explore the beauty
            </p>

            <h2 className="text-3xl font-bold tracking-tight md:text-4xl">
              Popular destinations
            </h2>

            <p className="mt-3 text-sm text-gray-500">
              Find your next favourite place in Thailand.
            </p>
          </div>

          <Link
            href="/destinations"
            className="text-sm font-semibold text-[#9a713f] transition hover:underline"
          >
            Explore all destinations →
          </Link>
        </div>

        <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
          {destinations.map((destination) => (
            <Link
              key={destination.slug}
              href={`/destinations/${destination.slug}`}
              className="group overflow-hidden rounded-2xl bg-white shadow-sm transition hover:-translate-y-1 hover:shadow-xl"
            >
              <div
                className="h-64 bg-cover bg-center transition duration-500 group-hover:scale-105"
                style={{ backgroundImage: `url('${destination.image}')` }}
              />

              <div className="p-5">
                <p className="text-xs font-medium text-gray-400">
                  {destination.country}
                </p>

                <div className="mt-1 flex items-center justify-between">
                  <h3 className="text-xl font-bold">{destination.name}</h3>

                  <span className="text-xs font-semibold text-[#b17c42]">
                    {destination.hotels}
                  </span>
                </div>

                <p className="mt-4 text-sm font-semibold text-[#9a713f]">
                  Explore stays →
                </p>
              </div>
            </Link>
          ))}
        </div>
      </section>

      {/* Featured Hotels */}
      <section id="hotels" className="bg-[#f0eee7] px-6 py-24">
        <div className="mx-auto max-w-7xl">
          <div className="mb-10">
            <p className="mb-3 text-xs font-bold uppercase tracking-[0.2em] text-[#b17c42]">
              Handpicked stays
            </p>

            <h2 className="text-3xl font-bold tracking-tight md:text-4xl">
              Places you will love
            </h2>

            <p className="mt-3 text-sm text-gray-500">
              Discover stays for your next Thailand adventure.
            </p>
          </div>

          <div className="grid gap-7 md:grid-cols-2 lg:grid-cols-3">
            {hotels.map((hotel) => (
              <article
                key={hotel.id}
                className="overflow-hidden rounded-2xl bg-white shadow-sm transition hover:-translate-y-1 hover:shadow-xl"
              >
                <div
                  className="relative h-60 bg-cover bg-center"
                  style={{ backgroundImage: `url('${hotel.image}')` }}
                >
                  <span className="absolute left-4 top-4 rounded-full bg-white px-3 py-1.5 text-xs font-semibold text-[#253c32]">
                    {hotel.type}
                  </span>
                </div>

                <div className="p-6">
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-gray-500">
                      {hotel.location}
                    </span>

                    <span className="text-sm font-bold text-[#b17c42]">
                      ★ {hotel.rating}
                    </span>
                  </div>

                  <h3 className="mt-3 text-xl font-bold">{hotel.name}</h3>

                  <div className="mt-5 flex items-center justify-between border-t border-gray-100 pt-5">
                    <p className="text-sm text-gray-500">
                      Starting from

                      <span className="mt-1 block text-lg font-bold text-[#253c32]">
                        {hotel.price}

                        <span className="text-xs font-normal text-gray-400">
                          {" "} / night
                        </span>
                      </span>
                    </p>

                    <Link
                      href={`/hotels/${hotel.id}`}
                      className="rounded-full border border-[#253c32] px-5 py-2.5 text-sm font-semibold text-[#253c32] transition hover:bg-[#253c32] hover:text-white"
                    >
                      View stay
                    </Link>
                  </div>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>

      {/* About */}
      <section id="about" className="bg-white px-6 py-20">
        <div className="mx-auto max-w-4xl text-center">
          <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#b17c42]">
            Travel smarter
          </p>

          <h2 className="mt-4 text-3xl font-bold md:text-4xl">
            A more personal way to travel.
          </h2>

          <p className="mx-auto mt-5 max-w-2xl leading-8 text-gray-500">
            TravelMate AI aims to make hotel discovery easier by understanding
            what matters to every traveller and helping them find stays that
            fit their preferences.
          </p>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-[#1d3028] px-6 py-10 text-white">
        <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-5 sm:flex-row">
          <Link href="/" className="text-2xl font-bold">
            TravelMate<span className="text-[#d6a66b]"> AI.</span>
          </Link>

          <p className="text-center text-xs text-white/60">
            © 2026 TravelMate AI. Built for better journeys.
          </p>

          <p className="text-xs text-white/60">
            Made with care in India.
          </p>
        </div>
      </footer>
    </main>
  );
}
