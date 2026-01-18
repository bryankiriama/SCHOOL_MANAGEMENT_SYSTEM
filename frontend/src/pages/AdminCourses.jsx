import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import useCourseStore from '../store/courseStore'
import useDepartmentStore from '../store/departmentStore'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faArrowLeft, faPlus, faTrash, faCog } from '@fortawesome/free-solid-svg-icons'

function AdminCourses() {
  const { courses, fetchCourses, createCourse, deleteCourse } = useCourseStore()
  const { departments, fetchDepartments } = useDepartmentStore()
  const [title, setTitle] = useState('')
  const [code, setCode] = useState('')
  const [description, setDescription] = useState('')
  const [creditUnits, setCreditUnits] = useState('')
  const [departmentId, setDepartmentId] = useState('')

  useEffect(() => {
    fetchCourses()
    fetchDepartments()
  }, [])

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      await createCourse({ title, code, description, credit_units: parseInt(creditUnits), department_id: parseInt(departmentId) })
      setTitle('')
      setCode('')
      setDescription('')
      setCreditUnits('')
      setDepartmentId('')
      alert('Course created')
    } catch (err) {
      alert('Failed to create course')
    }
  }

  const handleDelete = async (id) => {
    if (confirm('Delete this course?')) {
      await deleteCourse(id)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <nav className="bg-gradient-to-r from-orange-600 to-red-600 text-white shadow-lg">
        <div className="container mx-auto px-6 py-4">
          <Link to="/dashboard" className="flex items-center gap-2 text-lg font-semibold hover:text-gray-200 transition">
            <FontAwesomeIcon icon={faArrowLeft} /> Back to Dashboard
          </Link>
        </div>
      </nav>
      <div className="container mx-auto px-6 py-12">
        <div className="mb-8">
          <h2 className="text-4xl font-bold text-gray-800 mb-2 flex items-center gap-3">
            <FontAwesomeIcon icon={faCog} className="text-orange-600" /> Manage Courses
          </h2>
          <p className="text-gray-600 text-lg">Create and manage course offerings</p>
        </div>
        <div className="bg-white p-8 rounded-2xl shadow-xl mb-8 border-t-4 border-orange-500">
          <h3 className="text-2xl font-bold mb-6 flex items-center gap-2">
            <FontAwesomeIcon icon={faPlus} className="text-orange-500" /> Create New Course
          </h3>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <input type="text" placeholder="Course Title" value={title} onChange={(e) => setTitle(e.target.value)} className="px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent" required />
              <input type="text" placeholder="Course Code" value={code} onChange={(e) => setCode(e.target.value)} className="px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent" required />
            </div>
            <input type="text" placeholder="Description" value={description} onChange={(e) => setDescription(e.target.value)} className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent" />
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <input type="number" placeholder="Credit Units" value={creditUnits} onChange={(e) => setCreditUnits(e.target.value)} className="px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent" required />
              <select value={departmentId} onChange={(e) => setDepartmentId(e.target.value)} className="px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent" required>
                <option value="">Select Department</option>
                {departments.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}
              </select>
            </div>
            <button className="w-full bg-gradient-to-r from-orange-500 to-red-600 text-white px-6 py-3 rounded-lg font-semibold hover:from-orange-600 hover:to-red-700 transform hover:scale-105 transition duration-200 flex items-center justify-center gap-2">
              <FontAwesomeIcon icon={faPlus} /> Create Course
            </button>
          </form>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {courses.map((course) => (
            <div key={course.id} className="bg-white p-6 rounded-xl shadow-lg hover:shadow-2xl transition duration-300 border-l-4 border-orange-500">
              <h3 className="text-xl font-bold text-gray-800 mb-2">{course.title}</h3>
              <p className="text-orange-600 font-semibold mb-4">{course.code}</p>
              <button onClick={() => handleDelete(course.id)} className="w-full bg-gradient-to-r from-red-500 to-red-600 text-white px-4 py-2 rounded-lg font-semibold hover:from-red-600 hover:to-red-700 transform hover:scale-105 transition duration-200 flex items-center justify-center gap-2">
                <FontAwesomeIcon icon={faTrash} /> Delete
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default AdminCourses;
