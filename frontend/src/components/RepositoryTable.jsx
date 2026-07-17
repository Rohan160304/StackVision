import {
  ExternalLink,
  Trash2,
  ScanSearch,
  GitBranch,
} from "lucide-react";
import { useState } from "react";
import AddRepositoryModal from "./AddRepositoryModal";
import {
  deleteRepository,
  scanRepository,
} from "../services/dashboardService";

export default function RepositoryTable({
  repositories,
  refreshRepositories,
  refreshDashboard,
}) {
  const [isModalOpen, setIsModalOpen] = useState(false);
  async function handleDelete(id) {
  const confirmDelete = window.confirm(
    "Delete this repository?"
  );

  if (!confirmDelete) return;

  try {
    await deleteRepository(id);

    refreshRepositories();
    refreshDashboard();

  } catch (error) {
    console.error(error);
    alert("Failed to delete repository.");
  }
}

async function handleScan(id) {
  try {
    const result = await scanRepository(id);

    alert(
      `Scan completed!\n\nDetected:\n${result.technologies.join("\n")}`
    );

    refreshDashboard();

  } catch (error) {
    console.error(error);
    alert("Scan failed.");
  }
}

  return (
    <div className="mt-10">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold text-white">
          Repositories
        </h2>

        <button
  onClick={() => setIsModalOpen(true)}
  className="bg-cyan-500 hover:bg-cyan-600 px-5 py-2 rounded-lg font-semibold transition"
>
  + Add Repository
</button>
      </div>

      <div className="space-y-5">
        {repositories.length === 0 ? (
          <div className="bg-slate-900 rounded-2xl p-10 text-center text-slate-400">
            No repositories added yet.
          </div>
        ) : (
          repositories.map((repo) => (
            <div
              key={repo.id}
              className="bg-slate-900 rounded-2xl border border-slate-800 p-6 hover:border-cyan-500 transition"
            >
              <div className="flex justify-between items-start">
                <div className="space-y-3">
                  <div className="flex items-center gap-3">
                    <GitBranch className="text-cyan-400" size={22} />

                    <h3 className="text-xl font-semibold text-white">
                      {repo.owner} / {repo.repository_name}
                    </h3>
                  </div>

                  <a
                    href={repo.github_url}
                    target="_blank"
                    rel="noreferrer"
                    className="text-cyan-400 hover:underline flex items-center gap-2"
                  >
                    {repo.github_url}
                    <ExternalLink size={16} />
                  </a>
                </div>

                <div className="flex gap-3">
                  <button
  onClick={() => handleScan(repo.id)}
  className="flex items-center gap-2 bg-cyan-500 hover:bg-cyan-600 px-4 py-2 rounded-lg transition"
>
  <ScanSearch size={18} />
  Scan
</button>

                  <button
  onClick={() => handleDelete(repo.id)}
  className="flex items-center gap-2 bg-red-600 hover:bg-red-700 px-4 py-2 rounded-lg transition"
>
                    <Trash2 size={18} />
                    Delete
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
      <AddRepositoryModal
  isOpen={isModalOpen}
  onClose={() => setIsModalOpen(false)}
  onSuccess={() => {
    refreshRepositories();
    refreshDashboard();
  }}
/>
    </div>
  );
}