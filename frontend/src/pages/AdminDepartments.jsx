import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import useDepartmentStore from '../store/departmentStore'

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
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-blue-600 text-white p-4">
        <div className="container mx-auto">
          <Link to="/dashboard" className="text-xl font-bold">← Back to Dashboard</Link>
        </div>
      </nav>
      <div className="container mx-auto p-8">
        <h2 className="text-3xl font-bold mb-6">Manage Departments</h2>
        <div className="bg-white p-6 rounded-lg shadow mb-6">
          <h3 className="text-xl font-bold mb-4">Create Department</h3>
          <form onSubmit={handleSubmit}>
            <input type="text" placeholder="Name" value={name} onChange={(e) => setName(e.target.value)} className="w-full p-2 mb-4 border rounded" required />
            <input type="text" placeholder="Description" value={description} onChange={(e) => setDescription(e.target.value)} className="w-full p-2 mb-4 border rounded" />
            <input type="text" placeholder="Faculty" value={faculty} onChange={(e) => setFaculty(e.target.value)} className="w-full p-2 mb-4 border rounded" />
            <button className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600">Create</button>
          </form>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {departments.map((dept) => (
            <div key={dept.id} className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-xl font-bold">{dept.name}</h3>
              <p className="text-gray-600">{dept.faculty}</p>
              <p className="mt-2">{dept.description}</p>
              <button onClick={() => handleDelete(dept.id)} className="mt-4 bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600">Delete</button>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default AdminDepartments;
