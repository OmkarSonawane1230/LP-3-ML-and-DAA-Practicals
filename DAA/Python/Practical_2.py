# Practical 2: Huffman Encoding (Greedy Strategy)
import heapq


def print_codes(node, code):
    character, left, right = node
    if left is None and right is None:
        print(f"{character}: {code or '0'}")
        return
    print_codes(left, code + "0")
    print_codes(right, code + "1")


characters = ["a", "b", "c", "d", "e", "f"]
frequencies = [5, 9, 12, 13, 16, 45]

# The counter breaks ties so heap entries never compare tree nodes.
heap = []
counter = 0
for character, frequency in zip(characters, frequencies):
    heapq.heappush(heap, (frequency, counter, (character, None, None)))
    counter += 1

while len(heap) > 1:
    frequency1, _, left = heapq.heappop(heap)
    frequency2, _, right = heapq.heappop(heap)
    parent = ("", left, right)
    heapq.heappush(heap, (frequency1 + frequency2, counter, parent))
    counter += 1

print("Huffman codes:")
print_codes(heap[0][2], "")
