import { useNavigate, Link } from 'react-router-dom'
import useAuthStore from '../store/authStore'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faBook, faCheckCircle, faUser, faCog, faBuilding, faGraduationCap, faSignOutAlt } from '@fortawesome/free-solid-svg-icons'

function Dashboard() {
  const { role, logout } = useAuthStore()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <nav className="bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg">
        <div className="container mx-auto px-6 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold flex items-center gap-2">
            <FontAwesomeIcon icon={faGraduationCap} /> School Management System
          </h1>
          <button onClick={handleLogout} className="bg-white text-blue-600 px-6 py-2 rounded-full font-semibold hover:bg-gray-100 transform hover:scale-105 transition duration-200 flex items-center gap-2">
            <FontAwesomeIcon icon={faSignOutAlt} /> Logout
          </button>
        </div>
      </nav>
      <div className="container mx-auto px-6 py-12">
        <div className="mb-8">
          <h2 className="text-4xl font-bold text-gray-800 mb-2">Welcome Back!</h2>
          <p className="text-gray-600 text-lg">What would you like to do today?</p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <Link to="/courses" className="bg-white p-8 rounded-xl shadow-lg hover:shadow-2xl transform hover:-translate-y-2 transition duration-300 border-t-4 border-blue-500">
            <div className="text-4xl mb-4 text-blue-500">
              <FontAwesomeIcon icon={faBook} />
            </div>
            <h3 className="text-2xl font-bold mb-3 text-gray-800">Courses</h3>
            <p className="text-gray-600">Browse and explore available courses</p>
          </Link>
          <Link to="/my-courses" className="bg-white p-8 rounded-xl shadow-lg hover:shadow-2xl transform hover:-translate-y-2 transition duration-300 border-t-4 border-green-500">
            <div className="text-4xl mb-4 text-green-500">
              <FontAwesomeIcon icon={faCheckCircle} />
            </div>
            <h3 className="text-2xl font-bold mb-3 text-gray-800">My Courses</h3>
            <p className="text-gray-600">View your enrolled courses</p>
          </Link>
          <Link to="/profile" className="bg-white p-8 rounded-xl shadow-lg hover:shadow-2xl transform hover:-translate-y-2 transition duration-300 border-t-4 border-purple-500">
            <div className="text-4xl mb-4 text-purple-500">
              <FontAwesomeIcon icon={faUser} />
            </div>
            <h3 className="text-2xl font-bold mb-3 text-gray-800">Profile</h3>
            <p className="text-gray-600">Manage your account settings</p>
          </Link>
          {role === 'admin' && (
            <>
              <Link to="/admin/courses" className="bg-white p-8 rounded-xl shadow-lg hover:shadow-2xl transform hover:-translate-y-2 transition duration-300 border-t-4 border-orange-500">
                <div className="text-4xl mb-4 text-orange-500">
                  <FontAwesomeIcon icon={faCog} />
                </div>
                <h3 className="text-2xl font-bold mb-3 text-gray-800">Manage Courses</h3>
                <p className="text-gray-600">Create and edit courses</p>
              </Link>
              <Link to="/admin/departments" className="bg-white p-8 rounded-xl shadow-lg hover:shadow-2xl transform hover:-translate-y-2 transition duration-300 border-t-4 border-pink-500">
                <div className="text-4xl mb-4 text-pink-500">
                  <FontAwesomeIcon icon={faBuilding} />
                </div>
                <h3 className="text-2xl font-bold mb-3 text-gray-800">Manage Departments</h3>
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
