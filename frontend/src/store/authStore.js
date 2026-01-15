import { create } from 'zustand'
import api from '../utils/api'

const useAuthStore = create((set) => ({
  user: null,
  token: localStorage.getItem('token'),
  role: localStorage.getItem('role'),
  
  login: async (email, password) => {
    const response = await api.post('/auth/login', { email, password })
    const { access_token, role } = response.data
    localStorage.setItem('token', access_token)
    localStorage.setItem('role', role)
    set({ token: access_token, role, user: { email } })
    return response.data
  },
  
  register: async (full_name, email, password, role) => {
    await api.post('/auth/register', { full_name, email, password, role })
  },
  
  logout: () => {
    localStorage.removeItem('token')
    localStorage.removeItem('role')
    set({ user: null, token: null, role: null })
  },
  
  resetPassword: async (email, new_password) => {
    await api.patch('/auth/reset-password', { email, new_password })
  }
}))

export default useAuthStore;
