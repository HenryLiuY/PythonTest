import math

import statistics
import unittest

# statisData = statistics.calculate_avg_max([1.5, 1.2, 1.7, 1.9])
# print(statisData['average'])
#
# staticTest = statistics.calculate_avg_max([])
# if not staticTest:
#     print("Error happen")
# else:
#     print(staticTest['average'])

class TestCases(unittest.TestCase):
    def testReturn(self):
        statisData = statistics.calculate_avg_max([])
        self.assertTrue(math.isnan(statisData))
        statisData = statistics.calculate_avg_max([1, 3, 9])
        self.assertTrue((statisData['maximum'] > 3))

if __name__ == '__main__':
    unittest.main()
