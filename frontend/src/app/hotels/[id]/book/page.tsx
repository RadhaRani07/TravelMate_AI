
"use client";

import Link from "next/link";
import { Suspense, useState } from "react";
import { useParams, useRouter } from "next/navigation";

const hotels: Record<string, { name: string; location: string; price: number }> = {
  "riverside-grand": {
    name: "The Riverside Grand Hotel",
    location: "Bangkok, Thailand",
    price: 3500,
  },
  "tropical-paradise": {
    name: "Tropical Paradise Resort",
    location: "Phuket, Thailand",
    price: 4200,
  },
  "pattaya-coastal": {
    name: "Pattaya Coastal Retreat",
    location: "Pattaya, Thailand",
    price: 3200,
  },
  "mountain-view": {
    name: "Mountain View Retreat",
    location: "Chiang Mai, Thailand",
    price: 2800,
  },
  "krabi-tropical": {
    name: "Krabi Tropical Escape",
    location: "Krabi, Thailand",
    price: 3900,
  },
};

function BookingContent() {
  const params = useParams<{ id: string }>();
  const router = useRouter();

  const hotel = hotels[params.id];

  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [checkIn, setCheckIn] = useState("");
  const [checkOut, setCheckOut] = useState("");
  const [guests, setGuests] = useState("2");
  const [confirmed, setConfirmed] = useState(false);

  if (!hotel) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-[#faf9f6]">
        <div className="text-center">
          <h1 className="text-3xl font-bold">Hotel not found</h1>
          <Link href="/" className="mt-5 inline-block text-[#9a713f] underline">
            Return home
          </Link>
        </div>
      </main>
    );
  }

  const calculateNights = () => {
    if (!checkIn || !checkOut) return 0;

    const start = new Date(`${checkIn}T00:00:00`);
    const end = new Date(`${checkOut}T00:00:00`);

    return Math.max(
      0,
      Math.round((end.getTime() - start.getTime()) / 86400000)
    );
  };

  const nights = calculateNights();
  const totalPrice = nights * hotel.price;
  const today = new Date().toLocaleDateString("en-CA");

  const handleBooking = (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    if (nights <= 0) {
      alert("Please select a valid check-out date after check-in.");
      return;
    }

    setConfirmed(true);
  };

  if (confirmed) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-[#faf9f6] px-6 py-12">
        <div className="w-full max-w-xl rounded-3xl bg-white p-8 text-center shadow-lg">
          <div className="text-6xl">✓</div>

          <h1 className="mt-5 text-3xl font-bold text-[#253c32]">
            Demo Booking Confirmed!
          </h1>

          <p className="mt-4 text-gray-500">
            Thank you, {fullName}. Your demonstration booking details are ready.
          </p>

          <div className="mt-8 rounded-2xl bg-[#faf9f6] p-6 text-left">
            <p className="text-lg font-bold">{hotel.name}</p>
            <p className="mt-1 text-sm text-gray-500">{hotel.location}</p>

            <div className="mt-5 space-y-3 text-sm">
              <p>Guest: {fullName}</p>
              <p>Email: {email}</p>
              <p>Check-in: {checkIn}</p>
              <p>Check-out: {checkOut}</p>
              <p>Guests: {guests}</p>
              <p>Nights: {nights}</p>
              <p className="border-t border-gray-200 pt-3 text-lg font-bold">
                Demo total: ฿{totalPrice.toLocaleString("en-US")}
              </p>
            </div>
          </div>

          <p className="mt-5 text-xs leading-5 text-gray-400">
            This is a demo confirmation only. No actual hotel reservation or
            payment has been made.
          </p>

          <button
            onClick={() => router.push("/")}
            className="mt-7 w-full rounded-xl bg-[#253c32] px-6 py-4 font-semibold text-white hover:bg-[#385647]"
          >
            Back to Home
          </button>
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-[#faf9f6] text-[#20251f]">
      <header className="border-b border-black/5 bg-white">
        <nav className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">
          <Link href="/" className="text-2xl font-bold">
            TravelMate<span className="text-[#c58b48]"> AI.</span>
          </Link>

          <Link
            href={`/hotels/${params.id}`}
            className="text-sm font-semibold text-[#253c32]"
          >
            ← Back to Hotel
          </Link>
        </nav>
      </header>

      <section className="mx-auto max-w-4xl px-6 py-12">
        <h1 className="text-3xl font-bold md:text-4xl">
          Complete Your Booking
        </h1>

        <p className="mt-3 text-gray-500">
          Enter your details to create a demonstration booking.
        </p>

        <div className="mt-8 rounded-2xl border border-[#e9e3d9] bg-white p-6">
          <p className="text-sm text-gray-500">Selected hotel</p>
          <h2 className="mt-2 text-xl font-bold">{hotel.name}</h2>
          <p className="mt-1 text-sm text-gray-500">{hotel.location}</p>
          <p className="mt-4 text-2xl font-bold text-[#253c32]">
            ฿{hotel.price.toLocaleString("en-US")}
            <span className="text-sm font-normal text-gray-400"> / night</span>
          </p>
        </div>

        <form
          onSubmit={handleBooking}
          className="mt-8 rounded-2xl bg-white p-6 shadow-sm md:p-8"
        >
          <h2 className="text-xl font-bold">Guest Information</h2>

          <div className="mt-6 grid gap-6 md:grid-cols-2">
            <label className="text-sm font-semibold">
              Full Name
              <input
                type="text"
                required
                minLength={2}
                value={fullName}
                onChange={(e) => setFullName(e.target.value)}
                placeholder="Enter your full name"
                className="mt-2 w-full rounded-xl border border-gray-200 px-4 py-3 font-normal outline-none focus:border-[#253c32]"
              />
            </label>

            <label className="text-sm font-semibold">
              Email Address
              <input
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Enter your email"
                className="mt-2 w-full rounded-xl border border-gray-200 px-4 py-3 font-normal outline-none focus:border-[#253c32]"
              />
            </label>

            <label className="text-sm font-semibold">
              Check-in Date
              <input
                type="date"
                required
                min={today}
                value={checkIn}
                onChange={(e) => {
                  setCheckIn(e.target.value);
                  if (checkOut && e.target.value >= checkOut) {
                    setCheckOut("");
                  }
                }}
                className="mt-2 w-full rounded-xl border border-gray-200 px-4 py-3 font-normal outline-none focus:border-[#253c32]"
              />
            </label>

            <label className="text-sm font-semibold">
              Check-out Date
              <input
                type="date"
                required
                min={checkIn || today}
                value={checkOut}
                onChange={(e) => setCheckOut(e.target.value)}
                className="mt-2 w-full rounded-xl border border-gray-200 px-4 py-3 font-normal outline-none focus:border-[#253c32]"
              />
            </label>

            <label className="text-sm font-semibold">
              Number of Guests
              <select
                value={guests}
                onChange={(e) => setGuests(e.target.value)}
                className="mt-2 w-full rounded-xl border border-gray-200 px-4 py-3 font-normal outline-none focus:border-[#253c32]"
              >
                <option value="1">1 Guest</option>
                <option value="2">2 Guests</option>
                <option value="3">3 Guests</option>
                <option value="4">4 Guests</option>
                <option value="5">5 Guests</option>
              </select>
            </label>
          </div>

          {nights > 0 && (
            <div className="mt-8 rounded-xl bg-[#f5f2eb] p-5">
              <div className="flex justify-between text-sm">
                <span>Price per night</span>
                <span>฿{hotel.price.toLocaleString("en-US")}</span>
              </div>

              <div className="mt-3 flex justify-between text-sm">
                <span>Number of nights</span>
                <span>{nights}</span>
              </div>

              <div className="mt-4 flex justify-between border-t border-gray-300 pt-4 text-lg font-bold">
                <span>Estimated total</span>
                <span>฿{totalPrice.toLocaleString("en-US")}</span>
              </div>
            </div>
          )}

          <button
            type="submit"
            className="mt-8 w-full rounded-xl bg-[#253c32] px-6 py-4 font-semibold text-white transition hover:bg-[#385647]"
          >
            Confirm Demo Booking →
          </button>

          <p className="mt-4 text-center text-xs leading-5 text-gray-400">
            Demo only. No payment will be collected and no real hotel reservation
            will be created.
          </p>
        </form>
      </section>
    </main>
  );
}

export default function BookingPage() {
  return (
    <Suspense
      fallback={
        <main className="flex min-h-screen items-center justify-center bg-[#faf9f6]">
          <p className="text-gray-500">Loading booking page...</p>
        </main>
      }
    >
      <BookingContent />
    </Suspense>
  );
}
