class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # thinking that cars pos and speed are in linear equations,
        # we can calculate the times of each car reaching the target or des
        # we sort (increasing order) per pos and iterate from right to left 
        # then append the time per stack and compare the time of each car 
        # pop if faster than the top of the stack since it'll merge and slow down
        # return the len of stack (fleets of cars)

        # cars = sorted(list(zip(position,speed)))
        cars = sorted([(p,s) for p,s in zip(position, speed)], reverse=True)

        stack = []
        for p,s in cars:
            t = (target - p) / s
            
            if not stack or stack[-1] < t:
                stack.append(t)
            
        return len(stack)