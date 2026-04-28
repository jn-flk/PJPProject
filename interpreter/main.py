class VirtualMachine:
    def __init__(self, code : list[list[str]]):
        self.stack = []
        self.code = [instruction for instruction in code if instruction and instruction[0]]
        self.memory = {}
        self.label_dict = self._collect_labels()

    def _collect_labels(self):
        labels = {}
        for index, instruction in enumerate(self.code):
            if instruction[0] == "label":
                labels[str(instruction[1])] = index
        return labels

    def _correct_type(self, dtype, value):
        if dtype == "I":
            return int(value)
        if dtype == "F":
            return float(value)
        if dtype == "S":
            value = str(value)
            if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
                return value[1:-1]
            return value
        if dtype == "B":
            value = str(value).lower()
            if value == "true":
                return True
            if value == "false":
                return False
        if dtype == "FILE":
            return str(value)

    def _unary_helper(self, dtype):
        return self._correct_type(dtype, self.stack.pop())

    def _binary_helper(self, dtype):
        right = self._unary_helper(dtype)
        left = self._unary_helper(dtype)
        return left, right

    def run(self):
        instruction_pointer = 0
        while instruction_pointer < len(self.code):
            instruction = self.code[instruction_pointer]
            op = instruction[0]

            if op == "add":
                left, right = self._binary_helper(instruction[1])
                self.stack.append(left + right)

            elif op == "sub":
                left, right = self._binary_helper(instruction[1])
                self.stack.append(left - right)

            elif op == "mul":
                left, right = self._binary_helper(instruction[1])
                self.stack.append(left * right)

            elif op == "div":
                left, right = self._binary_helper(instruction[1])
                if instruction[1] == "I":
                    self.stack.append(left // right)
                else:
                    self.stack.append(left / right)

            elif op == "mod":
                left, right = self._binary_helper("I")
                self.stack.append(left % right)
            
            elif op == "uminus":
                right = self._unary_helper(instruction[1])
                self.stack.append(-right)
            
            elif op == "concat":
                left, right = self._binary_helper("S")
                self.stack.append(left + right)

            elif op == "and":
                left, right = self._binary_helper("B")
                self.stack.append(left and right)

            elif op == "or":
                left, right = self._binary_helper("B")
                self.stack.append(left or right)

            elif op == "gt":
                left, right = self._binary_helper(instruction[1])
                self.stack.append(left > right)

            elif op == "lt":
                left, right = self._binary_helper(instruction[1])
                self.stack.append(left < right)

            elif op == "eq":
                left, right = self._binary_helper(instruction[1])
                self.stack.append(left == right)

            elif op == "not":
                value = self._unary_helper("B")
                self.stack.append(not value)

            elif op == "itof":
                value = self._unary_helper("I")
                self.stack.append(float(value))

            elif op == "pop":
                self.stack.pop()
            
            elif op == "load":
                self.stack.append(self.memory[instruction[1]])

            elif op == "save":
                self.memory[instruction[1]] = self.stack.pop()

            elif op == "label":
                pass

            elif op == "jmp":
                instruction_pointer = self.label_dict[str(instruction[1])]

            elif op == "fjmp":
                value = self._unary_helper("B")
                if not value:
                    instruction_pointer = self.label_dict[str(instruction[1])]

            elif op == "push":
                value = instruction[2]
                self.stack.append(self._correct_type(instruction[1], value))

            elif op == "print":
                line = []
                for _ in range(int(instruction[1])):
                    line.append(self._unary_helper("S"))
                line.reverse()
                print("".join(line))
            
            elif op == "read":
                self.stack.append(self._correct_type(instruction[1], input()))

            elif op == "open":
                filename = self.stack.pop()
                self.stack.append(open(filename, "w"))

            elif op == "fwrite":
                file = self.stack.pop()
                line = []
                for _ in range(int(instruction[1])):
                    line.append(self._unary_helper("S"))
                line.reverse()
                file.write("".join(line))

            instruction_pointer += 1
