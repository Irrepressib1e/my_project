class CourseNotFoundException(Exception):
    def __init__(self, course_id):
        self.course_id = course_id
        super().__init__(f"Курс с id {course_id} не найден")
