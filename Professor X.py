#Professor X

#Pseudo-code:
#ill implement using recursion. ill make a function that investigates both the
#opportunity of skipping a student and including the student, updating the 
#amount of hours left and total skill level accordingly. ill have it return
#a list of the names of the group of students with the highest total skill level 
#within the specified available amount of hours. 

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

def group_finder(student_index: int, hours_left: int) -> tuple[int, list[str]]:
    """Finds the group with the highest skill level, within a certain amount 
    of hours.
    
    Args:
        student_index (int): index of student of interest
        hours_left (int): amount of hours available for the professor
    
    Returns:
        tuple[int, list[str]]: the total amount of skill and the names of the best group
    
    Raises:
        None
    
    Example:
        group_finder(0, 150)
        >>> Best skill: 297
            Best group: [np.str_('Steen'), np.str_('Børge'), np.str_('Marianne'), np.str_('Mogens')]
    
    """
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

