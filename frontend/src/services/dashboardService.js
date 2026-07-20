import axios from "axios";

const API = "http://127.0.0.1:8000/api/v1";

export async function getDashboard() {
  const response = await axios.get(`${API}/dashboard`);
  return response.data;
}

export async function getRepositories() {
  const response = await axios.get(`${API}/repositories`);
  return response.data;
}
export async function deleteRepository(id) {
  const token = localStorage.getItem("token");

  await axios.delete(
    `${API}/repositories/${id}`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );
}

export async function addRepository(githubUrl) {
  const token = localStorage.getItem("token");

  console.log("TOKEN =", token);

  const response = await axios.post(
    `${API}/repositories`,
    {
      github_url: githubUrl,
    },
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
}

export async function scanRepository(repositoryId) {
  const token = localStorage.getItem("token");

  const response = await axios.post(
    `${API}/scans/${repositoryId}`,
    {},
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
}
export async function getRepository(id) {
  const token = localStorage.getItem("token");

  const response = await axios.get(
    `${API}/repositories/${id}`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return response.data;
}

export async function getTechnologySummary() {
  const response = await axios.get(
    `${API}/dashboard/technologies`
  );

  return response.data;
}