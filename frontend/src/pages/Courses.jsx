import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import useCourseStore from '../store/courseStore'
import useEnrollmentStore from '../store/enrollmentStore'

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
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-blue-600 text-white p-4">
        <div className="container mx-auto">
          <Link to="/dashboard" className="text-xl font-bold">← Back to Dashboard</Link>
        </div>
      </nav>
      <div className="container mx-auto p-8">
        <h2 className="text-3xl font-bold mb-6">Available Courses</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {courses.map((course) => (
            <div key={course.id} className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-xl font-bold">{course.title}</h3>
              <p className="text-gray-600">{course.code}</p>
              <p className="mt-2">{course.description}</p>
              <p className="mt-2 text-sm">Credits: {course.credit_units}</p>
              <button
                onClick={() => handleEnroll(course.id)}
                className="mt-4 bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600"
              >
                Enroll
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default Courses;
