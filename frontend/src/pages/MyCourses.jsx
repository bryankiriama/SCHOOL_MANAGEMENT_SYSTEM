import { useEffect } from 'react'
import { Link } from 'react-router-dom'
import useEnrollmentStore from '../store/enrollmentStore'
import useCourseStore from '../store/courseStore'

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
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-blue-600 text-white p-4">
        <div className="container mx-auto">
          <Link to="/dashboard" className="text-xl font-bold">← Back to Dashboard</Link>
        </div>
      </nav>
      <div className="container mx-auto p-8">
        <h2 className="text-3xl font-bold mb-6">My Enrolled Courses</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {enrollments.map((enrollment) => {
            const course = getCourse(enrollment.course_id)
            return (
              <div key={enrollment.id} className="bg-white p-6 rounded-lg shadow">
                <h3 className="text-xl font-bold">{course?.title || 'Course'}</h3>
                <p className="text-gray-600">{course?.code}</p>
                <p className="mt-2">Semester: {enrollment.semester}</p>
                <p className="text-sm">Status: {enrollment.status}</p>
                <button
                  onClick={() => handleDrop(enrollment.id)}
                  className="mt-4 bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600"
                >
                  Drop Course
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
