import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const apiClient = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authService = {
  signup: (data) => apiClient.post('/auth/signup', data),
  login: (email, password) => apiClient.post('/auth/login', { email, password }),
  getProfile: (userId) => apiClient.get(`/auth/profile?user_id=${userId}`),
  updateProfile: (userId, data) => apiClient.put(`/auth/profile?user_id=${userId}`, data),
};

export const materialService = {
  upload: (formData) => apiClient.post('/material/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  list: (teacherId) => apiClient.get(`/material/list/${teacherId}`),
  get: (materialId) => apiClient.get(`/material/${materialId}`),
  delete: (materialId) => apiClient.delete(`/material/${materialId}`),
};

export default apiClient;
