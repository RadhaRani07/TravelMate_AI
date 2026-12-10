
import Link from "next/link";
import { notFound } from "next/navigation";

export const instant = false;

const destinationData: Record<
  string,
  {
    name: string;
    description: string;
    hotels: {
      id: string;
      name: string;
      location: string;
      price: string;
      rating: string;
      type: string;
      image: string;
    }[];
  }
> = {
  bangkok: {
    name: "Bangkok",
    description: "Discover city hotels, luxury stays and riverside escapes in Bangkok.",
    hotels: [
      {
        id: "riverside-grand",
        name: "The Riverside Grand Hotel",
        location: "Bangkok, Thailand",
        price: "฿3,500",
        rating: "4.9",
        type: "Luxury stay",
        image: "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=900&q=85",
      },
    ],
  },
  phuket: {
    name: "Phuket",
    description: "Explore beautiful beach resorts and tropical stays in Phuket.",
    hotels: [
      {
        id: "tropical-paradise",
        name: "Tropical Paradise Resort",
        location: "Phuket, Thailand",
        price: "฿4,200",
        rating: "4.8",
        type: "Beach resort",
        image: "https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=900&q=85",
      },
    ],
  },
  pattaya: {
    name: "Pattaya",
    description: "Find relaxing coastal stays and hotels in Pattaya.",
    hotels: [
      {
        id: "pattaya-coastal",
        name: "Pattaya Coastal Retreat",
        location: "Pattaya, Thailand",
        price: "฿3,200",
        rating: "4.7",
        type: "Coastal stay",
        image: "https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=900&q=85",
      },
    ],
  },
  "chiang-mai": {
    name: "Chiang Mai",
    description: "Discover peaceful mountain escapes and nature stays in Chiang Mai.",
    hotels: [
      {
        id: "mountain-view",
        name: "Mountain View Retreat",
        location: "Chiang Mai, Thailand",
        price: "฿2,800",
        rating: "4.7",
        type: "Nature escape",
        image: "https://images.unsplash.com/photo-1445019980597-93fa8acb246c?auto=format&fit=crop&w=900&q=85",
      },
    ],
  },
  krabi: {
    name: "Krabi",
    description: "Explore tropical landscapes and relaxing stays in Krabi.",
    hotels: [
      {
        id: "krabi-tropical",
        name: "Krabi Tropical Escape",
        location: "Krabi, Thailand",
        price: "฿3,900",
        rating: "4.8",
        type: "Tropical resort",
        image: "https://images.unsplash.com/photo-1530789253388-582c481c54b0?auto=format&fit=crop&w=900&q=85",
      },
    ],
  },
};

type PageProps = {
  params: Promise<{ city: string }>;
};

export default async function DestinationPage({ params }: PageProps) {
  const { city } = await params;
  const destination = destinationData[city.toLowerCase()];

  if (!destination) {
    notFound();
  }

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
            Explore Thailand
          </p>

          <h1 className="mt-4 text-5xl font-bold md:text-6xl">
            Hotels in {destination.name}
          </h1>

          <p className="mt-5 max-w-2xl leading-8 text-white/75">
            {destination.description}
          </p>

          <p className="mt-6 text-sm text-white/60">
            {destination.hotels.length} demo stay available
          </p>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-6 py-20">
        <div className="mb-10">
          <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#b17c42]">
            Handpicked stays
          </p>
          <h2 className="mt-3 text-3xl font-bold">
            Explore {destination.name}
          </h2>
          <p className="mt-3 text-sm text-gray-500">
            Browse our sample hotel recommendations.
          </p>
        </div>

        <div className="grid gap-7 md:grid-cols-2 lg:grid-cols-3">
          {destination.hotels.map((hotel) => (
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

        <div className="mt-14 text-center">
          <Link
            href="/destinations"
            className="font-semibold text-[#9a713f] hover:underline"
          >
            ← Explore other destinations
          </Link>
        </div>
      </section>

      <footer className="bg-[#1d3028] px-6 py-8 text-center text-xs text-white/60">
        © 2026 TravelMate AI. Built for better journeys.
      </footer>
    </main>
  );
}
