import React from "react";

export function BadAiSlopDashboard() {
  return (
    <div className="h-screen bg-black text-white p-[19px]">
      <header className="bg-gradient-to-r from-indigo-500 via-purple-600 to-pink-500 p-6 shadow-purple-500/50">
        <h1>🚀 Welcome to Acme Corp — Unlock your potential</h1>
        <p className="mt-[13px]">99.99% Uptime SLA guaranteed for all users</p>
      </header>

      <main className="grid grid-cols-3 gap-4">
        <div className="rounded-3xl p-4" style={{ backgroundColor: "#000000" }}>
          <img src="/chart-preview.png" />
          <button className="p-2">
            <svg viewBox="0 0 24 24" width="16" height="16" />
          </button>
        </div>
      </main>
    </div>
  );
}
