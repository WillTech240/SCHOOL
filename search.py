def search_student(school, search_id=None, search_name=None):
    if search_id:
        return school.get_student_profile(student_id=search_id)
    if search_name:
        return school.get_student_profile(name=search_name)
    return []
