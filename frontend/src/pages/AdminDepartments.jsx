import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import useDepartmentStore from '../store/departmentStore'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faArrowLeft, faPlus, faTrash, faBuilding } from '@fortawesome/free-solid-svg-icons'

function AdminDepartments() {
  const { departments, fetchDepartments, createDepartment, deleteDepartment } = useDepartmentStore()
  const [name, setName] = useState('')
  const [description, setDescription] = useState('')
  const [faculty, setFaculty] = useState('')

  useEffect(() => {
    fetchDepartments()
  }, [])

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      await createDepartment({ name, description, faculty })
      setName('')
      setDescription('')
      setFaculty('')
      alert('Department created')
    } catch (err) {
      alert('Failed to create department')
    }
  }

  const handleDelete = async (id) => {
    if (confirm('Delete this department?')) {
      await deleteDepartment(id)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <nav className="bg-gradient-to-r from-pink-600 to-purple-600 text-white shadow-lg">
        <div className="container mx-auto px-6 py-4">
          <Link to="/dashboard" className="flex items-center gap-2 text-lg font-semibold hover:text-gray-200 transition">
            <FontAwesomeIcon icon={faArrowLeft} /> Back to Dashboard
          </Link>
        </div>
      </nav>
      <div className="container mx-auto px-6 py-12">
        <div className="mb-8">
          <h2 className="text-4xl font-bold text-gray-800 mb-2 flex items-center gap-3">
            <FontAwesomeIcon icon={faBuilding} className="text-pink-600" /> Manage Departments
          </h2>
          <p className="text-gray-600 text-lg">Create and manage academic departments</p>
        </div>
        <div className="bg-white p-8 rounded-2xl shadow-xl mb-8 border-t-4 border-pink-500">
          <h3 className="text-2xl font-bold mb-6 flex items-center gap-2">
            <FontAwesomeIcon icon={faPlus} className="text-pink-500" /> Create New Department
          </h3>
          <form onSubmit={handleSubmit} className="space-y-4">
            <input type="text" placeholder="Department Name" value={name} onChange={(e) => setName(e.target.value)} className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent" required />
            <input type="text" placeholder="Description" value={description} onChange={(e) => setDescription(e.target.value)} className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent" />
            <input type="text" placeholder="Faculty" value={faculty} onChange={(e) => setFaculty(e.target.value)} className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent" />
            <button className="w-full bg-gradient-to-r from-pink-500 to-purple-600 text-white px-6 py-3 rounded-lg font-semibold hover:from-pink-600 hover:to-purple-700 transform hover:scale-105 transition duration-200 flex items-center justify-center gap-2">
              <FontAwesomeIcon icon={faPlus} /> Create Department
            </button>
          </form>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {departments.map((dept) => (
            <div key={dept.id} className="bg-white p-6 rounded-xl shadow-lg hover:shadow-2xl transition duration-300 border-l-4 border-pink-500">
              <div className="flex items-center gap-2 mb-3">
                <FontAwesomeIcon icon={faBuilding} className="text-pink-500" />
                <h3 className="text-xl font-bold text-gray-800">{dept.name}</h3>
              </div>
              <p className="text-pink-600 font-semibold mb-2">{dept.faculty}</p>
              <p className="text-gray-600 mb-4">{dept.description}</p>
              <button onClick={() => handleDelete(dept.id)} className="w-full bg-gradient-to-r from-red-500 to-red-600 text-white px-4 py-2 rounded-lg font-semibold hover:from-red-600 hover:to-red-700 transform hover:scale-105 transition duration-200 flex items-center justify-center gap-2">
                <FontAwesomeIcon icon={faTrash} /> Delete
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default AdminDepartments;
