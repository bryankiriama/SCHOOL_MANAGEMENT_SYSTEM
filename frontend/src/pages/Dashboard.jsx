import { useNavigate, Link } from 'react-router-dom'
import useAuthStore from '../store/authStore'

function Dashboard() {
  const { role, logout } = useAuthStore()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-blue-600 text-white p-4">
        <div className="container mx-auto flex justify-between items-center">
          <h1 className="text-xl font-bold">School Management System</h1>
          <button onClick={handleLogout} className="bg-red-500 px-4 py-2 rounded hover:bg-red-600">
            Logout
          </button>
        </div>
      </nav>
      <div className="container mx-auto p-8">
        <h2 className="text-3xl font-bold mb-6">Dashboard</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <Link to="/courses" className="bg-white p-6 rounded-lg shadow hover:shadow-lg">
            <h3 className="text-xl font-bold mb-2">Courses</h3>
            <p className="text-gray-600">View all available courses</p>
          </Link>
          <Link to="/my-courses" className="bg-white p-6 rounded-lg shadow hover:shadow-lg">
            <h3 className="text-xl font-bold mb-2">My Courses</h3>
            <p className="text-gray-600">View your enrolled courses</p>
          </Link>
          <Link to="/profile" className="bg-white p-6 rounded-lg shadow hover:shadow-lg">
            <h3 className="text-xl font-bold mb-2">Profile</h3>
            <p className="text-gray-600">View your profile</p>
          </Link>
          {role === 'admin' && (
            <>
              <Link to="/admin/courses" className="bg-white p-6 rounded-lg shadow hover:shadow-lg">
                <h3 className="text-xl font-bold mb-2">Manage Courses</h3>
                <p className="text-gray-600">Create and edit courses</p>
              </Link>
              <Link to="/admin/departments" className="bg-white p-6 rounded-lg shadow hover:shadow-lg">
                <h3 className="text-xl font-bold mb-2">Manage Departments</h3>
                <p className="text-gray-600">Create and edit departments</p>
              </Link>
            </>
          )}
        </div>
      </div>
    </div>
  )
}

export default Dashboard;
