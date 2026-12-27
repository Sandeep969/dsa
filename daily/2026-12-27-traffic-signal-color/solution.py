# https://leetcode.com/problems/traffic-signal-color/


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"


if __name__ == "__main__":
    s = Solution()
    assert s.trafficSignal(60) == "Red"
    assert s.trafficSignal(5) == "Invalid"
    assert s.trafficSignal(0) == "Green"
    assert s.trafficSignal(30) == "Orange"
    assert s.trafficSignal(29) == "Invalid"
    assert s.trafficSignal(31) == "Red"
    assert s.trafficSignal(90) == "Red"
    assert s.trafficSignal(91) == "Invalid"
    print("ok")
