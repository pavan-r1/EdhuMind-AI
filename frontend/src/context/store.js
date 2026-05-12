import { create } from 'zustand';

export const useAuthStore = create((set) => ({
  user: null,
  token: localStorage.getItem('access_token'),
  isLoading: false,

  setUser: (user) => set({ user }),
  
  setToken: (token) => {
    localStorage.setItem('access_token', token);
    set({ token });
  },

  setLoading: (loading) => set({ isLoading: loading }),

  logout: () => {
    localStorage.removeItem('access_token');
    set({ user: null, token: null });
  },

  isAuthenticated: () => {
    const token = localStorage.getItem('access_token');
    return !!token;
  },
}));

export const useMaterialStore = create((set) => ({
  materials: [],
  selectedMaterial: null,
  isLoading: false,

  setMaterials: (materials) => set({ materials }),
  setSelectedMaterial: (material) => set({ selectedMaterial: material }),
  setLoading: (loading) => set({ isLoading: loading }),
  
  addMaterial: (material) => set((state) => ({
    materials: [material, ...state.materials],
  })),

  removeMaterial: (materialId) => set((state) => ({
    materials: state.materials.filter(m => m._id !== materialId),
  })),
}));

export const useUIStore = create((set) => ({
  sidebarOpen: true,
  darkMode: localStorage.getItem('darkMode') === 'true',

  toggleSidebar: () => set((state) => ({ sidebarOpen: !state.sidebarOpen })),
  
  toggleDarkMode: () => set((state) => {
    localStorage.setItem('darkMode', !state.darkMode);
    return { darkMode: !state.darkMode };
  }),
}));
