
import Link from "next/link";
import { notFound } from "next/navigation";

export const instant = false;

const hotelData = {
  "riverside-grand": {
    name: "The Riverside Grand Hotel",
    location: "Bangkok, Thailand",
    price: "฿3,500",
    rating: "4.9",
    type: "Luxury stay",
    image:
      "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1600&q=90",
    description:
      "Experience a relaxing stay in Bangkok with beautiful surroundings, elegant interiors and convenient access to the city.",
    amenities: ["Free Wi-Fi", "Swimming Pool", "Restaurant", "Air Conditioning", "Room Service", "Fitness Centre"],
  },
  "tropical-paradise": {
    name: "Tropical Paradise Resort",
    location: "Phuket, Thailand",
    price: "฿4,200",
    rating: "4.8",
    type: "Beach resort",
    image:
      "https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=1600&q=90",
    description:
      "Enjoy a tropical escape in Phuket with beautiful resort-style surroundings and a peaceful holiday atmosphere.",
    amenities: ["Beach Access", "Free Wi-Fi", "Swimming Pool", "Restaurant", "Spa", "Air Conditioning"],
  },
  "pattaya-coastal": {
    name: "Pattaya Coastal Retreat",
    location: "Pattaya, Thailand",
    price: "฿3,200",
    rating: "4.7",
    type: "Coastal stay",
    image:
      "https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=1600&q=90",
    description:
      "Discover a comfortable coastal getaway in Pattaya, ideal for travellers looking for a relaxing break.",
    amenities: ["Sea Views", "Free Wi-Fi", "Swimming Pool", "Restaurant", "Parking", "Air Conditioning"],
  },
  "mountain-view": {
    name: "Mountain View Retreat",
    location: "Chiang Mai, Thailand",
    price: "฿2,800",
    rating: "4.7",
    type: "Nature escape",
    image:
      "https://images.unsplash.com/photo-1445019980597-93fa8acb246c?auto=format&fit=crop&w=1600&q=90",
    description:
      "Relax in a peaceful nature-inspired setting surrounded by the beautiful atmosphere of Chiang Mai.",
    amenities: ["Mountain Views", "Free Wi-Fi", "Garden", "Restaurant", "Parking", "Air Conditioning"],
  },
  "krabi-tropical": {
    name: "Krabi Tropical Escape",
    location: "Krabi, Thailand",
    price: "฿3,900",
    rating: "4.8",
    type: "Tropical resort",
    image:
      "https://images.unsplash.com/photo-1530789253388-582c481c54b0?auto=format&fit=crop&w=1600&q=90",
    description:
      "Enjoy a tropical-inspired stay in Krabi and explore the beauty of Thailand's coastal landscapes.",
    amenities: ["Beach Access", "Free Wi-Fi", "Swimming Pool", "Restaurant", "Spa", "Air Conditioning"],
  },
};

type PageProps = {
  params: Promise<{ id: string }>;
};

export default async function HotelDetailsPage({ params }: PageProps) {
  const { id } = await params;
  const hotel = hotelData[id as keyof typeof hotelData];

  if (!hotel) {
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

      <section className="mx-auto max-w-7xl px-6 py-12">
        <Link
          href="/"
          className="text-sm font-semibold text-[#9a713f] hover:underline"
        >
          ← Back to destinations
        </Link>

        <div
          className="mt-7 h-[300px] overflow-hidden rounded-3xl bg-cover bg-center sm:h-[450px]"
          style={{ backgroundImage: `url('${hotel.image}')` }}
        />

        <div className="mt-9 grid gap-10 lg:grid-cols-[1fr_350px]">
          <div>
            <span className="rounded-full bg-[#eee7db] px-4 py-2 text-xs font-bold text-[#9a713f]">
              {hotel.type}
            </span>

            <h1 className="mt-5 text-3xl font-bold tracking-tight md:text-5xl">
              {hotel.name}
            </h1>

            <p className="mt-4 text-gray-500">
              <span className="mr-2">📍</span>
              {hotel.location}
            </p>

            <p className="mt-7 max-w-3xl leading-8 text-gray-600">
              {hotel.description}
            </p>

            <div className="mt-10">
              <h2 className="text-2xl font-bold">Hotel amenities</h2>

              <div className="mt-6 grid grid-cols-2 gap-4 sm:grid-cols-3">
                {hotel.amenities.map((amenity) => (
                  <div
                    key={amenity}
                    className="rounded-xl border border-gray-200 bg-white p-4 text-sm font-medium"
                  >
                    ✓ {amenity}
                  </div>
                ))}
              </div>
            </div>
          </div>

          <aside className="h-fit rounded-2xl bg-white p-7 shadow-sm">
            <p className="text-sm text-gray-500">Guest rating</p>

            <p className="mt-2 text-3xl font-bold text-[#b17c42]">
              ★ {hotel.rating}
            </p>

            <div className="my-6 border-t border-gray-100" />

            <p className="text-sm text-gray-500">Starting price</p>

            <p className="mt-2 text-3xl font-bold text-[#253c32]">
              {hotel.price}
            </p>

            <p className="mt-1 text-sm text-gray-400">
              per night (demo price)
            </p>

            <Link
              href={`/hotels/${id}/book`}
              className="mt-7 block w-full rounded-xl bg-[#253c32] px-5 py-4 text-center font-semibold text-white transition hover:bg-[#385647]"
            >
              Book This Hotel →
            </Link>

            <p className="mt-4 text-center text-xs leading-5 text-gray-400">
              Demo booking only. No real payment or hotel reservation will be made.
            </p>
          </aside>
        </div>
      </section>

      <footer className="bg-[#1d3028] px-6 py-8 text-center text-xs text-white/60">
        © 2026 TravelMate AI. Built for better journeys.
      </footer>
    </main>
  );
}
