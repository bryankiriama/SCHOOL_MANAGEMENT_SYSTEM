import { Link } from 'react-router-dom'
import useAuthStore from '../store/authStore'

function Profile() {
  const { user, role } = useAuthStore()

  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-blue-600 text-white p-4">
        <div className="container mx-auto">
          <Link to="/dashboard" className="text-xl font-bold">← Back to Dashboard</Link>
        </div>
      </nav>
      <div className="container mx-auto p-8">
        <div className="bg-white p-8 rounded-lg shadow-md max-w-md mx-auto">
          <h2 className="text-3xl font-bold mb-6">Profile</h2>
          <div className="mb-4">
            <label className="font-bold">Email:</label>
            <p className="text-gray-700">{user?.email || localStorage.getItem('email')}</p>
          </div>
          <div className="mb-4">
            <label className="font-bold">Role:</label>
            <p className="text-gray-700 capitalize">{role}</p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Profile;
