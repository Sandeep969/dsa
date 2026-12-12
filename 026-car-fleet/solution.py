# https://leetcode.com/problems/car-fleet/


class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)  # closest to target first
        stack = []  # arrival time of each fleet's slowest car
        for pos, sp in cars:
            t = (target - pos) / sp
            if not stack or t > stack[-1]:
                stack.append(t)
            # else this car catches the fleet ahead and takes its time
        return len(stack)


def brute(target, position, speed):
    cars = sorted(zip(position, speed), reverse=True)
    times = [(target - p) / s for p, s in cars]
    # a car leads a new fleet only if it is slower than everything ahead of it
    return sum(1 for i, t in enumerate(times) if all(t > u for u in times[:i]))


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert s.carFleet(10, [3], [3]) == 1
    assert s.carFleet(100, [0, 2, 4], [4, 2, 1]) == 1
    assert s.carFleet(10, [0, 4, 2], [2, 1, 3]) == 1
    assert s.carFleet(10, [6, 8], [3, 2]) == 2
    assert s.carFleet(10, [0, 2, 4], [1, 1, 1]) == 3
    assert s.carFleet(5, [4], [1]) == 1
    for _ in range(300):
        target = random.randint(8, 30)
        position = random.sample(range(target), random.randint(1, 6))
        speed = [random.randint(1, 5) for _ in position]
        assert s.carFleet(target, position, speed) == brute(target, position, speed), (
            target,
            position,
            speed,
        )
    print("ok")
