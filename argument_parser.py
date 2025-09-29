
import argparse

print("Hello argument parser")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--number1", help="Enter Number1")
    parser.add_argument("--number2", help="Enter Number2")
    parser.add_argument("--operation", help="Enter Operation", choices=["add", "subtract", "multiply"])
    args = parser.parse_args()
    n1=int(args.number1)
    n2 = int(args.number2)
    result = None
    if args.operation=="add":
        result=n1+n2
    if args.operation=="subtract":
        result=n1-n2
    if args.operation=="multiply":
        result=n1*n2
    print(result)