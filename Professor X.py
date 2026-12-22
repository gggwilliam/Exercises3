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
names = []
group_skill = 0

def group_finder(student_index, hours_left):
    if student_index == len(students):
        return 0, []
    elif supervision_hours[student_index] <= hours_left:
        hours_left -= supervision_hours[student_index]
        return names, group_skill

