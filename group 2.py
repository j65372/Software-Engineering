import re
from typing import Union, Tuple


class Calculator:

    def __init__(self):
        """初始化"""
        self.history = []
        self.current_expression = ""

    def validate_input(self, expression: str) -> bool:
        """验证输入表达式是否合法"""
        # 移除空格
        expression = expression.replace(" ", "")

        # 检查是否包含非法字符
        if not re.match(r'^[0-9+\-*/().]+$', expression):
            return False

        # 检查括号匹配
        if expression.count('(') != expression.count(')'):
            return False

        # 检查除零
        if '/0' in expression.replace('/0.0', '').replace('/0.00', ''):
            return False

        return True

    def evaluate(self, expression: str) -> Union[float, str]:
        """计算数学表达式的值"""
        try:
            # 验证输入
            if not self.validate_input(expression):
                return "错误：无效的表达式"

            # 移除空格
            expression = expression.replace(" ", "")

            # 安全评估（仅允许数字和基本运算符）
            result = self._safe_eval(expression)

            # 记录历史
            self.history.append({
                'expression': expression,
                'result': result
            })
            self.current_expression = expression

            # 返回结果，处理浮点数显示
            if isinstance(result, float):
                if result == int(result):
                    return int(result)
            return result

        except ZeroDivisionError:
            return "错误：除数不能为零"
        except SyntaxError:
            return "错误：表达式语法错误"
        except Exception as e:
            return f"错误：{str(e)}"

    def _safe_eval(self, expression: str) -> float:
        """安全地评估数学表达式"""
        # 首先处理括号
        while '(' in expression:
            # 找到最内层的括号
            start = expression.rfind('(')
            end = expression.find(')', start)
            if end == -1:
                raise SyntaxError("括号不匹配")

            # 递归计算括号内的表达式
            inner_result = self._evaluate_simple(expression[start + 1:end])
            expression = expression[:start] + str(inner_result) + expression[end + 1:]

        return self._evaluate_simple(expression)

    def _evaluate_simple(self, expression: str) -> float:
        """计算不含括号的简单表达式，先处理乘除，后处理加减"""
        # 处理负号
        if expression.startswith('-'):
            expression = '0' + expression

        # 第一步：处理乘除法
        tokens = re.findall(r'[\d.]+|[+\-*/]', expression)
        i = 0
        while i < len(tokens):
            if tokens[i] == '*' or tokens[i] == '/':
                left = float(tokens[i - 1])
                right = float(tokens[i + 1])
                if tokens[i] == '*':
                    result = left * right
                else:
                    if right == 0:
                        raise ZeroDivisionError("除数不能为零")
                    result = left / right
                tokens = tokens[:i - 1] + [str(result)] + tokens[i + 2:]
            else:
                i += 1

        # 第二步：处理加减法
        result = float(tokens[0])
        i = 1
        while i < len(tokens):
            if tokens[i] == '+':
                result += float(tokens[i + 1])
            elif tokens[i] == '-':
                result -= float(tokens[i + 1])
            i += 2

        return result

    def get_history(self) -> list:
        """获取计算历史"""
        return self.history

    def clear_history(self):
        """清空历史记录"""
        self.history = []


def main():
    """主函数 - 交互式界面"""
    calculator = Calculator()
    print("=" * 50)
    print("欢迎使用四则运算计算器")
    print("支持: +, -, *, / 以及括号 ()")
    print("输入 'quit' 或 'exit' 退出程序")
    print("输入 'history' 查看历史记录")
    print("输入 'clear' 清空历史记录")
    print("=" * 50)

    while True:
        try:
            user_input = input("\n请输入表达式: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("程序已结束")
                break

            if user_input.lower() == 'history':
                if calculator.get_history():
                    print("\n计算历史:")
                    for item in calculator.get_history():
                        print(f"  {item['expression']} = {item['result']}")
                else:
                    print("暂无历史记录")
                continue

            if user_input.lower() == 'clear':
                calculator.clear_history()
                print("历史记录已清空")
                continue

            if not user_input:
                print("请输入有效的表达式")
                continue

            result = calculator.evaluate(user_input)
            print(f"结果: {result}")

        except KeyboardInterrupt:
            print("\n\n程序已退出")
            break
        except Exception as e:
            print(f"发生错误: {e}")


if __name__ == "__main__":
    main()