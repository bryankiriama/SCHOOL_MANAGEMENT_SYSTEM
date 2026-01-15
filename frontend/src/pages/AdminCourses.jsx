import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import useCourseStore from '../store/courseStore'
import useDepartmentStore from '../store/departmentStore'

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
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-blue-600 text-white p-4">
        <div className="container mx-auto">
          <Link to="/dashboard" className="text-xl font-bold">← Back to Dashboard</Link>
        </div>
      </nav>
      <div className="container mx-auto p-8">
        <h2 className="text-3xl font-bold mb-6">Manage Courses</h2>
        <div className="bg-white p-6 rounded-lg shadow mb-6">
          <h3 className="text-xl font-bold mb-4">Create Course</h3>
          <form onSubmit={handleSubmit}>
            <input type="text" placeholder="Title" value={title} onChange={(e) => setTitle(e.target.value)} className="w-full p-2 mb-4 border rounded" required />
            <input type="text" placeholder="Code" value={code} onChange={(e) => setCode(e.target.value)} className="w-full p-2 mb-4 border rounded" required />
            <input type="text" placeholder="Description" value={description} onChange={(e) => setDescription(e.target.value)} className="w-full p-2 mb-4 border rounded" />
            <input type="number" placeholder="Credit Units" value={creditUnits} onChange={(e) => setCreditUnits(e.target.value)} className="w-full p-2 mb-4 border rounded" required />
            <select value={departmentId} onChange={(e) => setDepartmentId(e.target.value)} className="w-full p-2 mb-4 border rounded" required>
              <option value="">Select Department</option>
              {departments.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}
            </select>
            <button className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600">Create</button>
          </form>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {courses.map((course) => (
            <div key={course.id} className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-xl font-bold">{course.title}</h3>
              <p className="text-gray-600">{course.code}</p>
              <button onClick={() => handleDelete(course.id)} className="mt-4 bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600">Delete</button>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default AdminCourses;
