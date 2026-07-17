import {
  LayoutDashboard,
  FolderGit2,
  ScanSearch,
  History,
  Settings,
} from "lucide-react";

const menu = [
  {
    icon: LayoutDashboard,
    title: "Dashboard",
  },
  {
    icon: FolderGit2,
    title: "Repositories",
  },
  {
    icon: ScanSearch,
    title: "Scanner",
  },
  {
    icon: History,
    title: "Scan History",
  },
  {
    icon: Settings,
    title: "Settings",
  },
];

export default function Sidebar() {
  return (
    <aside className="w-64 bg-slate-900 border-r border-slate-800 p-6">
      <h1 className="text-2xl font-bold text-cyan-400 mb-10">
        StackVision
      </h1>

      <nav className="space-y-3">
        {menu.map((item) => {
          const Icon = item.icon;

          return (
            <button
              key={item.title}
              className="w-full flex items-center gap-3 p-3 rounded-xl hover:bg-slate-800 transition"
            >
              <Icon size={20} />
              <span>{item.title}</span>
            </button>
          );
        })}
      </nav>
    </aside>
  );
}