class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        # counting sort
        # draw a picture
        maxpos = max(max(seats), max(students))

        seat_count = [0] * (maxpos + 1) # positions are 1-indexed
        student_count = [0] * (maxpos + 1) # +1 so that posiitn 100 ->index 100

        # build the picture
        for seat in seats:
            seat_count[seat] += 1
        for student in students:
            student_count[student] += 1
        
        to_be_seated = len(students) # initially, no one seated
        res = 0
        i, j = 0, 0
        while to_be_seated > 0:
            if seat_count[i] == 0: i += 1
            if student_count[j] == 0: j += 1
            if seat_count[i] > 0 and student_count[j] > 0:
                seat_count[i] -= 1
                student_count[j] -= 1
                res += abs(i - j) # distance bt st and seat
                to_be_seated -= 1
        
        return res
