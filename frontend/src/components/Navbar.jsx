import { Bell, Search, UserCircle2 } from "lucide-react";

export default function Navbar() {
  return (
    <header className="h-16 border-b border-slate-800 bg-slate-900 flex items-center justify-between px-8">
      <div className="flex items-center gap-3 bg-slate-800 rounded-xl px-4 py-2 w-96">
        <Search size={18} />

        <input
          type="text"
          placeholder="Search..."
          className="bg-transparent outline-none w-full text-white placeholder-slate-400"
        />
      </div>

      <div className="flex items-center gap-5">
        <Bell className="cursor-pointer hover:text-cyan-400" />

        <UserCircle2
          size={34}
          className="cursor-pointer hover:text-cyan-400"
        />
      </div>
    </header>
  );
}