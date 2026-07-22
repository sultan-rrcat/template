// src/lib/api.ts
//
// Central axios instance.
// - Reads VITE_API_URL from config.
// - Automatically attaches the JWT from localStorage on every request.
// - Redirects to /login on 401.

import axios from 'axios';
import { config } from '@/config';

export const apiClient = axios.create({
  baseURL: config.apiUrl,
  headers: { 'Content-Type': 'application/json' },
});

// ── Request interceptor: attach JWT ───────────────────────────────────────
apiClient.interceptors.request.use((reqConfig) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    reqConfig.headers.Authorization = `Bearer ${token}`;
  }
  return reqConfig;
});

// ── Response interceptor: handle 401 ─────────────────────────────────────
apiClient.interceptors.response.use(
  (res) => res,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  },
);

// ── Typed API helpers (extend as needed) ──────────────────────────────────
export const api = {
  auth: {
    login: async (email: string, password: string) => {
      const res = await apiClient.post<{ access_token: string }>(
        '/api/v1/auth/login',
        { email, password },
      );
      return res.data;
    },
    register: async (email: string, password: string) => {
      const res = await apiClient.post('/api/v1/auth/register', { email, password });
      return res.data;
    },
  },
  users: {
    me: async () => {
      const res = await apiClient.get('/api/v1/users/me');
      return res.data;
    },
  },
};
