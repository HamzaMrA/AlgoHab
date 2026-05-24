import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000/api"
});

export function setAuthToken(token) {
  if (token) {
    api.defaults.headers.common.Authorization = `Bearer ${token}`;
  } else {
    delete api.defaults.headers.common.Authorization;
  }
}

export async function loginRequest(email, password) {
  const body = new URLSearchParams({
    username: email,
    password
  });
  const response = await api.post("/auth/login", body, {
    headers: { "Content-Type": "application/x-www-form-urlencoded" }
  });
  return response.data;
}

export async function registerRequest(payload) {
  const response = await api.post("/auth/register", payload);
  return response.data;
}

export async function getMe() {
  const response = await api.get("/users/me");
  return response.data;
}

export async function updateMe(payload) {
  const response = await api.patch("/users/me", payload);
  return response.data;
}

export async function listAlgorithms(params) {
  const response = await api.get("/algorithms", { params });
  return response.data;
}

export async function getAlgorithm(slug) {
  const response = await api.get(`/algorithms/${slug}`);
  return response.data;
}

export async function viewAlgorithm(slug) {
  const response = await api.post(`/algorithms/${slug}/view`);
  return response.data;
}

export async function copyAlgorithm(slug) {
  const response = await api.post(`/algorithms/${slug}/copy`);
  return response.data;
}

export async function listComments(slug) {
  const response = await api.get(`/algorithms/${slug}/comments`);
  return response.data;
}

export async function createComment(slug, payload) {
  const response = await api.post(`/algorithms/${slug}/comments`, payload);
  return response.data;
}

export async function adminStats() {
  const response = await api.get("/admin/stats");
  return response.data;
}

export async function adminUsers(role) {
  const response = await api.get("/admin/users", { params: { role } });
  return response.data;
}

export async function createModerator(payload) {
  const response = await api.post("/admin/moderators", payload);
  return response.data;
}

export async function deleteUser(userId) {
  const response = await api.delete(`/admin/users/${userId}`);
  return response.data;
}

export async function createAlgorithm(payload) {
  const response = await api.post("/admin/algorithms", payload);
  return response.data;
}

export async function updateAlgorithm(id, payload) {
  const response = await api.patch(`/admin/algorithms/${id}`, payload);
  return response.data;
}

export async function deleteAlgorithm(id) {
  const response = await api.delete(`/admin/algorithms/${id}`);
  return response.data;
}

export default api;
