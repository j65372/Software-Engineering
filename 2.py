import random
import sys
import os


def generate_number():
    return random.randint(0, 100)


def get_operator():
    return random.choice(['+', '-', '*', '/'])


def calculate_result(numbers, operators):
    """根据数字和运算符列表计算结果"""
    result = numbers[0]
    for i in range(len(operators)):
        if operators[i] == '+':
            result = result + numbers[i + 1]
        elif operators[i] == '-':
            result = result - numbers[i + 1]
        elif operators[i] == '*':
            result = result * numbers[i + 1]
        elif operators[i] == '/':
            if numbers[i + 1] == 0:
                numbers[i + 1] = 1  # 防止除以0
            result = result / numbers[i + 1]
    return result


def format_expression(numbers, operators):
    """格式化表达式字符串"""
    expr = str(numbers[0])
    for i, op in enumerate(operators):
        if op == '/' and numbers[i + 1] != 0:
            num = numbers[i + 1]
            if isinstance(num, float) and num == int(num):
                expr += f" {op} {int(num)}"
            else:
                expr += f" {op} {num}"
        else:
            expr += f" {op} {numbers[i + 1]}"
    return expr


def generate_expression():
    """生成四则运算题目"""
    num_count = random.randint(3, 5)  # 随机选择3-5个操作数
    numbers = [generate_number() for _ in range(num_count)]
    operators = [get_operator() for _ in range(num_count - 1)]
    result = calculate_result(numbers, operators)
    expression = format_expression(numbers, operators)

    if isinstance(result, float) and result == int(result):
        result = int(result)
    else:
        result = round(result, 2)

    return expression, result


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    exercises = [generate_expression() for _ in range(n)]

    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, "result.txt")

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("Student ID: 2053590\n\n")
        for i, (expr, result) in enumerate(exercises, 1):
            f.write(f"{i}. {expr} = {result}\n")


if __name__ == "__main__":
    main()