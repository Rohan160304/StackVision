import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

import { getRepository } from "../services/dashboardService";

export default function RepositoryDetails() {
  const { id } = useParams();

  const [repository, setRepository] = useState(null);

  useEffect(() => {
    async function loadRepository() {
      try {
        const data = await getRepository(id);
        setRepository(data);
      } catch (error) {
        console.error(error);
      }
    }

    loadRepository();
  }, [id]);

  if (!repository) {
    return (
      <div className="flex flex-col items-center gap-4">
  <div className="w-10 h-10 border-4 border-cyan-500 border-t-transparent rounded-full animate-spin"></div>

  <p className="text-slate-300">
    Loading Repository...
  </p>
</div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-950 text-white p-10">
      <Link
  to="/"
  className="inline-block mb-6 bg-cyan-600 hover:bg-cyan-700 px-4 py-2 rounded-lg transition"
>
  ← Back to Dashboard
</Link>
      <h1 className="text-4xl font-bold">
        {repository.owner} / {repository.repository_name}
      </h1>

      <a
        href={repository.github_url}
        target="_blank"
        rel="noreferrer"
        className="text-cyan-400 hover:underline"
      >
        {repository.github_url}
      </a>

      <div className="grid grid-cols-2 gap-6 mt-10">

        <div className="bg-slate-900 rounded-xl p-6">
          <h3 className="text-slate-400">Owner</h3>
          <p className="text-2xl mt-2">
            {repository.owner}
          </p>
        </div>

        <div className="bg-slate-900 rounded-xl p-6">
          <h3 className="text-slate-400">Repository</h3>
          <p className="text-2xl mt-2">
            {repository.repository_name}
          </p>
        </div>

      </div>

      <div className="bg-slate-900 rounded-xl p-6 mt-8">
        <h2 className="text-2xl font-bold mb-4">
          Detected Technologies
        </h2>

        {repository.technologies &&
        repository.technologies.length > 0 ? (
          <div className="flex flex-wrap gap-3">
            {repository.technologies.map((tech) => (
              <span
                key={tech.id}
                className="bg-cyan-500/20 border border-cyan-500 text-cyan-300 px-4 py-2 rounded-full font-semibold hover:bg-cyan-500/30 transition"
              >
                {tech.name}
              </span>
            ))}
          </div>
        ) : (
          <p className="text-slate-400">
            No technologies detected yet.
          </p>
        )}
      </div>
        <div className="grid grid-cols-2 gap-6 mt-8">

  <div className="bg-slate-900 rounded-xl p-6">
    <h3 className="text-slate-400">
      Latest Scan Status
    </h3>

    <p
  className={`text-2xl mt-2 ${
    repository.latest_scan?.status === "Completed"
      ? "text-green-400"
      : "text-yellow-400"
  }`}
>
      {repository.latest_scan
        ? repository.latest_scan.status
        : "Not scanned"}
    </p>
  </div>

  <div className="bg-slate-900 rounded-xl p-6">
    <h3 className="text-slate-400">
      Last Scan
    </h3>

    <p className="text-lg mt-2">
      {repository.latest_scan
        ? new Date(
            repository.latest_scan.completed_at
          ).toLocaleString()
        : "Never"}
    </p>
  </div>

</div>
    </div>
  );
}