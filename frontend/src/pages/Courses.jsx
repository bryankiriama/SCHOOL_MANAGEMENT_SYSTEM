import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import useCourseStore from '../store/courseStore'
import useEnrollmentStore from '../store/enrollmentStore'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faArrowLeft, faBook, faAward } from '@fortawesome/free-solid-svg-icons'

function Courses() {
  const { courses, fetchCourses } = useCourseStore()
  const enrollCourse = useEnrollmentStore((state) => state.enrollCourse)
  const [semester, setSemester] = useState('Spring 2024')

  useEffect(() => {
    fetchCourses()
  }, [])

  const handleEnroll = async (courseId) => {
    try {
      await enrollCourse(courseId, semester)
      alert('Enrolled successfully')
    } catch (err) {
      alert('Enrollment failed')
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <nav className="bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg">
        <div className="container mx-auto px-6 py-4">
          <Link to="/dashboard" className="flex items-center gap-2 text-lg font-semibold hover:text-gray-200 transition">
            <FontAwesomeIcon icon={faArrowLeft} /> Back to Dashboard
          </Link>
        </div>
      </nav>
      <div className="container mx-auto px-6 py-12">
        <div className="mb-8">
          <h2 className="text-4xl font-bold text-gray-800 mb-2 flex items-center gap-3">
            <FontAwesomeIcon icon={faBook} className="text-blue-600" /> Available Courses
          </h2>
          <p className="text-gray-600 text-lg">Explore and enroll in courses</p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {courses.map((course) => (
            <div key={course.id} className="bg-white p-6 rounded-xl shadow-lg hover:shadow-2xl transform hover:-translate-y-1 transition duration-300 border-l-4 border-blue-500">
              <div className="flex items-center gap-2 mb-3">
                <FontAwesomeIcon icon={faBook} className="text-blue-500" />
                <h3 className="text-xl font-bold text-gray-800">{course.title}</h3>
              </div>
              <p className="text-sm text-blue-600 font-semibold mb-2">{course.code}</p>
              <p className="text-gray-600 mb-4">{course.description}</p>
              <div className="flex items-center gap-2 mb-4 text-sm text-gray-500">
                <FontAwesomeIcon icon={faAward} />
                <span>Credits: {course.credit_units}</span>
              </div>
              <button
                onClick={() => handleEnroll(course.id)}
                className="w-full bg-gradient-to-r from-blue-500 to-purple-600 text-white px-4 py-2 rounded-lg font-semibold hover:from-blue-600 hover:to-purple-700 transform hover:scale-105 transition duration-200"
              >
                Enroll Now
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default Courses;
