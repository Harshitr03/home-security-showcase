"use client";
import React,{ useState, useEffect } from "react";
import Link from "next/link";

export default function Navbar() {
    const [stats, setStats] = useState(null);
    const [showStats, setShowStats] = useState(false);
    useEffect(() => {
    if (showStats) {
      fetch("/py/pi-stats")
        .then((res) => res.json())
        .then((data) => setStats(data))
        .catch(() => setStats({ error: "Unable to fetch" }));
    }
  }, [showStats]);

  return (
    <nav className="bg-gray-900 text-white px-6 flex justify-between w-screen">
        <header className="py-6 flex justify-between items-center sticky top-0 z-50 bg-card-light dark:bg-card-dark transition-colors duration-500">
        <div className="flex items-center space-x-9 w-full">
        <div className="flex items-center text-3xl font-bold interactive text-gray-800 dark:text-gray-100 ml-10 mr-20">
        <a className="hover:text-primary transition">IDK</a>
        </div>
        <nav className="hidden md:flex flex-grow justify-center space-x-8 text-sm font-medium">
            <Link href="/videos">Recordings</Link>
            <Link href="/">Live Stream</Link>
            <button
          onMouseEnter={() => setShowStats(true)}
          onMouseLeave={() => setShowStats(false)}
          className="ml-290 px-4 hover:bg-gray-600 rounded-lg">
          Pi Stats
        </button>

        {showStats && stats && (
          <div
            onMouseEnter={() => setShowStats(true)}
            onMouseLeave={() => setShowStats(false)}
            className="absolute right-0 mt-10 w-56 bg-gray-800 text-white shadow-lg rounded-lg p-3 z-50"
          >
            {stats.error ? (
              <p>{stats.error}</p>
            ) : (
              <>
                <p> CPU: {stats.cpu}%</p>
                <p> RAM: {stats.memory}%</p>
                <p> Disk: {stats.disk}%</p>
                <p> Temp: {stats.temperature}°C</p>
              </>
            )}
          </div>
        )}
        </nav>
    </div>
</header>
    </nav>
  );
}
