import { create } from 'zustand'
import api from '../utils/api'

const useCourseStore = create((set) => ({
  courses: [],
  
  fetchCourses: async () => {
    const response = await api.get('/courses')
    set({ courses: response.data })
  },
  
  createCourse: async (courseData) => {
    const response = await api.post('/courses', courseData)
    set((state) => ({ courses: [...state.courses, response.data] }))
  },
  
  updateCourse: async (id, courseData) => {
    const response = await api.put(`/courses/${id}`, courseData)
    set((state) => ({
      courses: state.courses.map(c => c.id === id ? response.data : c)
    }))
  },
  
  deleteCourse: async (id) => {
    await api.delete(`/courses/${id}`)
    set((state) => ({ courses: state.courses.filter(c => c.id !== id) }))
  }
}))

export default useCourseStore;
