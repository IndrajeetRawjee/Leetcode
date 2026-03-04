from typing import List
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # Condition is:
        #     if student[i] == sandwitch[j]: student.dequeue and sandwitch.dequeue
        #     if student[i] != sandwitch[j]: student.dequeue and student.enqueue 
        #     Have vounter which grows on each dequeue and enqueue of student. 
        #   If Pointer reaches len of students, break
        pointer = 0

        while len(sandwiches) > 0 or pointer == len(students):
            if students[0] == sandwiches[0]:
                students.pop(0)
                sandwiches.pop(0)
            else:
                student = students.pop(0)
                students.append(student)
                pointer += 1
        
        return len(students)

students = [1,1,0,0]
sandwiches = [0,1,0,1]
cls = Solution()

print(cls.countStudents(students,sandwiches))