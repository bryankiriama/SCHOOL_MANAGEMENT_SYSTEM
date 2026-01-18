import { create } from 'zustand'
import api from '../utils/api'

const useEnrollmentStore = create((set) => ({
  enrollments: [],
  
  fetchMyEnrollments: async () => {
    const response = await api.get('/enrollments/me')
    set({ enrollments: response.data })
  },
  
  enrollCourse: async (course_id, semester) => {
    const response = await api.post('/enrollments', { course_id, semester })
    set((state) => ({ enrollments: [...state.enrollments, response.data] }))
  },
  
  dropCourse: async (id) => {
    await api.delete(`/enrollments/${id}`)
    set((state) => ({ enrollments: state.enrollments.filter(e => e.id !== id) }))
  }
}))

export default useEnrollmentStore;
