
import Link from "next/link";

const destinations = [
  {
    name: "Bangkok",
    country: "Thailand",
    hotels: "120+ stays",
    slug: "bangkok",
    description: "Explore vibrant city life, shopping and luxury hotels.",
    image: "https://images.unsplash.com/photo-1508009603885-50cf7c579365?auto=format&fit=crop&w=900&q=85",
  },
  {
    name: "Phuket",
    country: "Thailand",
    hotels: "95+ stays",
    slug: "phuket",
    description: "Discover tropical beaches and beautiful resorts.",
    image: "https://images.unsplash.com/photo-1530789253388-582c481c54b0?auto=format&fit=crop&w=900&q=85",
  },
  {
    name: "Pattaya",
    country: "Thailand",
    hotels: "80+ stays",
    slug: "pattaya",
    description: "Enjoy coastal views and relaxing beach escapes.",
    image: "https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=900&q=85",
  },
  {
    name: "Chiang Mai",
    country: "Thailand",
    hotels: "65+ stays",
    slug: "chiang-mai",
    description: "Experience mountain scenery and peaceful retreats.",
    image: "https://images.unsplash.com/photo-1513415564515-763d91423bdd?auto=format&fit=crop&w=900&q=85",
  },
  {
    name: "Krabi",
    country: "Thailand",
    hotels: "50+ stays",
    slug: "krabi",
    description: "Explore stunning coastlines and tropical landscapes.",
    image: "https://images.unsplash.com/photo-1530789253388-582c481c54b0?auto=format&fit=crop&w=900&q=85",
  },
];

export default function AllDestinationsPage() {
  return (
    <main className="min-h-screen bg-[#faf9f6] text-[#20251f]">
      <header className="border-b border-black/5 bg-white">
        <nav className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <Link href="/" className="text-2xl font-bold tracking-tight">
            TravelMate<span className="text-[#c58b48]"> AI.</span>
          </Link>

          <Link
            href="/"
            className="rounded-full border border-[#253c32] px-5 py-2.5 text-sm font-semibold text-[#253c32] transition hover:bg-[#253c32] hover:text-white"
          >
            ← Home
          </Link>
        </nav>
      </header>

      <section className="bg-[#253c32] px-6 py-20 text-white md:py-28">
        <div className="mx-auto max-w-7xl">
          <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#e5bb88]">
            Discover Thailand
          </p>

          <h1 className="mt-4 text-5xl font-bold md:text-6xl">
            Explore all destinations
          </h1>

          <p className="mt-5 max-w-2xl leading-8 text-white/75">
            Find your favourite destination and discover sample stays for
            your next Thailand adventure.
          </p>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-6 py-20">
        <div className="mb-10">
          <h2 className="text-3xl font-bold">Popular places in Thailand</h2>
          <p className="mt-3 text-sm text-gray-500">
            Choose a destination to explore its hotel recommendations.
          </p>
        </div>

        <div className="grid gap-7 sm:grid-cols-2 lg:grid-cols-3">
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

              <div className="p-6">
                <p className="text-xs font-medium text-gray-400">
                  {destination.country}
                </p>

                <div className="mt-2 flex items-center justify-between">
                  <h3 className="text-2xl font-bold">{destination.name}</h3>
                  <span className="text-xs font-semibold text-[#b17c42]">
                    {destination.hotels}
                  </span>
                </div>

                <p className="mt-3 text-sm leading-6 text-gray-500">
                  {destination.description}
                </p>

                <p className="mt-5 text-sm font-bold text-[#9a713f]">
                  Explore stays →
                </p>
              </div>
            </Link>
          ))}
        </div>
      </section>

      <footer className="bg-[#1d3028] px-6 py-8 text-center text-xs text-white/60">
        © 2026 TravelMate AI. Built for better journeys.
      </footer>
    </main>
  );
}
