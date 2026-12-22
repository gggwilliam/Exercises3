#Professor X

import numpy as np

data = np.genfromtxt(
    'data/firstyear_project_students.csv',
    delimiter=',',
    names=True,
    dtype=None,
    encoding='utf-8'
)

students = data['name']
supervision_hours = data['supervision_hours']
skill_level = data['skill_level']

def group_finder(student_index, hours_left):
    if student_index == len(students):
        return 0, []
    skip_skill, skip_name = group_finder(student_index + 1, hours_left)

    if supervision_hours[student_index] <= hours_left:

            include_skill, include_name = group_finder(student_index + 1, hours_left - supervision_hours[student_index])
            include_skill += skill_level[student_index]
            include_name = [students[student_index]] + include_name

            if include_skill > skip_skill:
                return include_skill, include_name

    return skip_skill, skip_name

best_skill, best_group = group_finder(0, 150)

print("Best skill:", best_skill)
print("Best group:", best_group)

