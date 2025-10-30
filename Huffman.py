from collections import Counter
from typing import List, Dict

class Node:
    def __init__(self, current_data: str, prob: float):
        self.current_data = current_data
        self.prob = prob

    def __lt__(self, other):
        return self.prob < other.prob


def count_freq(input_str: str) -> Dict[str, int]:
    return dict(Counter(input_str))


def entropy(input_str: str) -> List[Node]:
    freq = count_freq(input_str)
    total = len(input_str)
    nodes = []

    for char, count in freq.items():
        prob = count / total
        nodes.append(Node(current_data=char, prob=prob))
    
    return nodes


def _huff_codes_recursive(nodes: List[Node], code: Dict[str, str]):
    if len(nodes) == 1:
        return

    nodes.sort()

    first_min = nodes[0]
    second_min = nodes[1]
    
    sum_node = Node(
        current_data=first_min.current_data + second_min.current_data,
        prob=first_min.prob + second_min.prob
    )
    
    nodes = nodes[2:]
    nodes.append(sum_node)
    
    _huff_codes_recursive(nodes, code)

    for char in first_min.current_data:
        code[char] = code.get(char, "") + "0"
        
    for char in second_min.current_data:
        code[char] = code.get(char, "") + "1"


def huff_codes(input_str: str):
    nodes = entropy(input_str)
    code: Dict[str, str] = {}
    _huff_codes_recursive(nodes[:], code)

    file = open("huff_code_output.bin", "w")
    for char in input_str:
        file.write(f"{code[char]}")
    for char, huff_code in code.items():
        file.write(f"\n{ord(char):08b}  {huff_code}")
    file.close()

    sorted_codes = sorted(code.items())

    for char, huff_code in sorted_codes:
        print(f"{char} : {huff_code}")

def huff_decode(file_name: str) : 
    input_file = open(file_name, "r")  
    message = input_file.readline()
    chars_code = {}
    for line in input_file.readlines() :
        key , value = line.split()
        chars_code[value] = chr(int(key,2))
    current_code = ""
    output_file = open("huff_decode_output.txt", "w")
    for char in message : 
        current_code += char 
        if current_code in chars_code.keys(): 
            output_file.writelines(chars_code[current_code])
            current_code = ""
    input_file.close()
    output_file.close()


if __name__ == "__main__":
    testcase = open("huff_testcase.txt", "r")
    input_str = testcase.readline()
    print("enter the number of your choise")
    huff_codes(input_str)
    huff_decode("huff_code_output.bin")
