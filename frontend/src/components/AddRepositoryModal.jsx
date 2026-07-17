import { useState } from "react";
import { addRepository } from "../services/dashboardService";

export default function AddRepositoryModal({
  isOpen,
  onClose,
  onSuccess,
}) {
  const [githubUrl, setGithubUrl] = useState("");
  async function handleAddRepository() {
  try {
    await addRepository(githubUrl);

    setGithubUrl("");

    onClose();

    if (onSuccess) {
      onSuccess();
    }

  } catch (error) {
    console.error(error);
    alert("Failed to add repository.");
  }
}

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black/60 flex justify-center items-center z-50">
      <div className="bg-slate-900 rounded-2xl p-8 w-[500px] border border-slate-700">

        <h2 className="text-2xl font-bold mb-6">
          Add Repository
        </h2>

        <label className="block text-slate-300 mb-2">
          GitHub Repository URL
        </label>

        <input
          type="text"
          value={githubUrl}
          onChange={(e) => setGithubUrl(e.target.value)}
          placeholder="https://github.com/facebook/react"
          className="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white outline-none focus:border-cyan-500"
        />

        <div className="flex justify-end gap-3 mt-8">

          <button
            onClick={onClose}
            className="px-5 py-2 rounded-lg bg-slate-700 hover:bg-slate-600"
          >
            Cancel
          </button>

          <button
  onClick={handleAddRepository}
  className="px-5 py-2 rounded-lg bg-cyan-500 hover:bg-cyan-600"
>
  Add Repository
</button>

        </div>

      </div>
    </div>
  );
}