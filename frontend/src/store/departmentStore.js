import { create } from 'zustand'
import api from '../utils/api'

const useDepartmentStore = create((set) => ({
  departments: [],
  
  fetchDepartments: async () => {
    const response = await api.get('/departments')
    set({ departments: response.data })
  },
  
  createDepartment: async (deptData) => {
    const response = await api.post('/departments', deptData)
    set((state) => ({ departments: [...state.departments, response.data] }))
  },
  
  updateDepartment: async (id, deptData) => {
    const response = await api.put(`/departments/${id}`, deptData)
    set((state) => ({
      departments: state.departments.map(d => d.id === id ? response.data : d)
    }))
  },
  
  deleteDepartment: async (id) => {
    await api.delete(`/departments/${id}`)
    set((state) => ({ departments: state.departments.filter(d => d.id !== id) }))
  }
}))

export default useDepartmentStore;
