import { Link } from 'react-router-dom'
import useAuthStore from '../store/authStore'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faArrowLeft, faUser, faEnvelope, faUserTag } from '@fortawesome/free-solid-svg-icons'

function Profile() {
  const { user, role } = useAuthStore()

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <nav className="bg-gradient-to-r from-purple-600 to-pink-600 text-white shadow-lg">
        <div className="container mx-auto px-6 py-4">
          <Link to="/dashboard" className="flex items-center gap-2 text-lg font-semibold hover:text-gray-200 transition">
            <FontAwesomeIcon icon={faArrowLeft} /> Back to Dashboard
          </Link>
        </div>
      </nav>
      <div className="container mx-auto px-6 py-12">
        <div className="bg-white p-10 rounded-2xl shadow-2xl max-w-2xl mx-auto">
          <div className="text-center mb-8">
            <div className="w-24 h-24 bg-gradient-to-r from-purple-500 to-pink-500 rounded-full mx-auto mb-4 flex items-center justify-center text-white text-4xl">
              <FontAwesomeIcon icon={faUser} />
            </div>
            <h2 className="text-4xl font-bold text-gray-800 mb-2">My Profile</h2>
            <p className="text-gray-500">Your account information</p>
          </div>
          <div className="space-y-6">
            <div className="border-l-4 border-purple-500 pl-6 py-4 bg-gray-50 rounded-r-lg">
              <div className="flex items-center gap-3 mb-2">
                <FontAwesomeIcon icon={faEnvelope} className="text-purple-500" />
                <label className="font-bold text-gray-700">Email Address</label>
              </div>
              <p className="text-gray-800 text-lg">{user?.email || localStorage.getItem('email')}</p>
            </div>
            <div className="border-l-4 border-pink-500 pl-6 py-4 bg-gray-50 rounded-r-lg">
              <div className="flex items-center gap-3 mb-2">
                <FontAwesomeIcon icon={faUserTag} className="text-pink-500" />
                <label className="font-bold text-gray-700">Role</label>
              </div>
              <p className="text-gray-800 text-lg capitalize">
                <span className="inline-block px-4 py-2 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-full font-semibold">
                  {role}
                </span>
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Profile;
