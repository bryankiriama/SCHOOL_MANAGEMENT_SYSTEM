import { useEffect } from 'react'
import { Link } from 'react-router-dom'
import useEnrollmentStore from '../store/enrollmentStore'
import useCourseStore from '../store/courseStore'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faArrowLeft, faCheckCircle, faTrash, faCalendar } from '@fortawesome/free-solid-svg-icons'

function MyCourses() {
  const { enrollments, fetchMyEnrollments, dropCourse } = useEnrollmentStore()
  const courses = useCourseStore((state) => state.courses)

  useEffect(() => {
    fetchMyEnrollments()
  }, [])

  const getCourse = (courseId) => courses.find(c => c.id === courseId)

  const handleDrop = async (enrollmentId) => {
    if (confirm('Are you sure you want to drop this course?')) {
      try {
        await dropCourse(enrollmentId)
        alert('Course dropped')
      } catch (err) {
        alert('Failed to drop course')
      }
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <nav className="bg-gradient-to-r from-green-600 to-blue-600 text-white shadow-lg">
        <div className="container mx-auto px-6 py-4">
          <Link to="/dashboard" className="flex items-center gap-2 text-lg font-semibold hover:text-gray-200 transition">
            <FontAwesomeIcon icon={faArrowLeft} /> Back to Dashboard
          </Link>
        </div>
      </nav>
      <div className="container mx-auto px-6 py-12">
        <div className="mb-8">
          <h2 className="text-4xl font-bold text-gray-800 mb-2 flex items-center gap-3">
            <FontAwesomeIcon icon={faCheckCircle} className="text-green-600" /> My Enrolled Courses
          </h2>
          <p className="text-gray-600 text-lg">Manage your course enrollments</p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {enrollments.map((enrollment) => {
            const course = getCourse(enrollment.course_id)
            return (
              <div key={enrollment.id} className="bg-white p-6 rounded-xl shadow-lg hover:shadow-2xl transform hover:-translate-y-1 transition duration-300 border-l-4 border-green-500">
                <div className="flex items-center gap-2 mb-3">
                  <FontAwesomeIcon icon={faCheckCircle} className="text-green-500" />
                  <h3 className="text-xl font-bold text-gray-800">{course?.title || 'Course'}</h3>
                </div>
                <p className="text-sm text-green-600 font-semibold mb-2">{course?.code}</p>
                <div className="flex items-center gap-2 mb-2 text-sm text-gray-600">
                  <FontAwesomeIcon icon={faCalendar} />
                  <span>Semester: {enrollment.semester}</span>
                </div>
                <p className="text-sm mb-4">
                  <span className="inline-block px-3 py-1 bg-green-100 text-green-700 rounded-full font-semibold">
                    {enrollment.status}
                  </span>
                </p>
                <button
                  onClick={() => handleDrop(enrollment.id)}
                  className="w-full bg-gradient-to-r from-red-500 to-red-600 text-white px-4 py-2 rounded-lg font-semibold hover:from-red-600 hover:to-red-700 transform hover:scale-105 transition duration-200 flex items-center justify-center gap-2"
                >
                  <FontAwesomeIcon icon={faTrash} /> Drop Course
                </button>
              </div>
            )
          })}
        </div>
      </div>
    </div>
  )
}

export default MyCourses;
