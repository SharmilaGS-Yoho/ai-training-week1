import numpy as np
marks = np.array([[70, 80, 90],
[60, 75, 85],
[88, 92, 79],
[55, 65, 70]])

print("Shape :",marks.shape)
print("Dtype :",marks.dtype)
print("Size :",marks.size)


# print("First Two Student Marks",marks[:2])
# print("Last SubjectMarks",marks[:,2])
print("First Two Student's Last SUbject",marks[:2,-1])

print("Subject wise Average",np.sum(marks, axis=0))
print("Student wise Average",np.sum(marks, axis=1))

print("Broadcating 5",marks + 5)

weights = np.array([0.3, 0.3, 0.4])

scores = np.dot(marks,weights)

print("Weighted scored:", scores)