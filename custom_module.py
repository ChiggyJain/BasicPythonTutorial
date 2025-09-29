import sys
sys.path.append("/var/www/html/CJPersonal/LearningTech/Python/")
import modules.calculateSum as cs

print(sys.path)
totalSum = cs.calculateSum(10,2)
print(totalSum)