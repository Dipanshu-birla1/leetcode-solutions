class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return (
            -1
            if "HHH" in hamsters
            or hamsters.endswith("HH")
            or hamsters.startswith("HH")
            or hamsters == "H"
            else hamsters.count("H") - hamsters.count("H.H")
        )