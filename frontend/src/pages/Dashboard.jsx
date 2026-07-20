import { useEffect, useState } from "react";
import {
  FolderGit2,
  ScanSearch,
  Cpu,
  Activity,
} from "lucide-react";

import {
  getDashboard,
  getRepositories,
} from "../services/dashboardService";

import RepositoryTable from "../components/RepositoryTable";
import TechnologyChart from "../components/TechnologyChart";
import {getTechnologySummary,} from "../services/dashboardService";

export default function Dashboard() {
  const [dashboard, setDashboard] = useState({
    total_repositories: 0,
    total_scans: 0,
    total_technologies: 0,
  });

  const [repositories, setRepositories] = useState([]);
  const [technologyData, setTechnologyData] = useState([]);
  async function loadTechnologySummary() {
  try {
    const data = await getTechnologySummary();
    setTechnologyData(data);
  } catch (error) {
    console.error(error);
  }
}

  useEffect(() => {
  loadDashboard();
  loadRepositories();
  loadTechnologySummary();
}, []);

  async function loadDashboard() {
    try {
      const data = await getDashboard();
      setDashboard(data);
    } catch (error) {
      console.error(error);
    }
  }

  async function loadRepositories() {
    try {
      const data = await getRepositories();
      setRepositories(data);
    } catch (error) {
      console.error(error);
    }
  }

  const stats = [
    {
      title: "Repositories",
      value: dashboard.total_repositories,
      icon: FolderGit2,
      color: "from-cyan-500 to-blue-600",
    },
    {
      title: "Scans",
      value: dashboard.total_scans,
      icon: ScanSearch,
      color: "from-violet-500 to-purple-600",
    },
    {
      title: "Technologies",
      value: dashboard.total_technologies,
      icon: Cpu,
      color: "from-emerald-500 to-green-600",
    },
    {
      title: "Success Rate",
      value: "100%",
      icon: Activity,
      color: "from-orange-500 to-red-500",
    },
  ];

  return (
  <div className="p-8">
    <h1 className="text-4xl font-bold mb-2">
      StackVision Dashboard
    </h1>

    <p className="text-slate-400 mb-8">
      Analyze GitHub repositories and visualize technology stacks.
    </p>


      <div className="flex justify-end mb-8">
  <button
    onClick={() => {
      localStorage.removeItem("token");
      window.location.href = "/login";
    }}
    className="bg-red-600 hover:bg-red-700 px-5 py-2 rounded-lg transition font-semibold"
  >
    Logout
  </button>
</div>

      <div className="grid grid-cols-4 gap-6">
        {stats.map((item) => {
          const Icon = item.icon;

          return (
            <div
              key={item.title}
              className={`rounded-2xl bg-gradient-to-r ${item.color} p-6 shadow-xl hover:scale-105 transition duration-300`}
            >
              <div className="flex justify-between items-center">
                <div>
                  <p className="text-white/80">
                    {item.title}
                  </p>

                  <h2 className="text-4xl font-bold mt-3">
                    {item.value}
                  </h2>
                </div>

                <Icon size={42} />
              </div>
            </div>
          );
        })}
      </div>

      <RepositoryTable
  repositories={repositories}
  refreshRepositories={loadRepositories}
  refreshDashboard={loadDashboard}
/>
<TechnologyChart data={technologyData} />
    </div>
  );
}