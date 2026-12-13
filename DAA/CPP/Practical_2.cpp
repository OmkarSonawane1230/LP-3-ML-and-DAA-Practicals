// Practical 2: Huffman Encoding (Greedy Strategy)
#include <iostream>
#include <queue>
#include <string>
#include <vector>
using namespace std;

struct Node {
    char character;
    int frequency;
    Node *left;
    Node *right;

    Node(char ch, int freq, Node *leftChild = nullptr, Node *rightChild = nullptr)
        : character(ch), frequency(freq), left(leftChild), right(rightChild) {}
};

struct CompareFrequency {
    bool operator()(Node *a, Node *b) {
        return a->frequency > b->frequency;
    }
};

void printCodes(Node *node, string code) {
    if (node->left == nullptr && node->right == nullptr) {
        cout << node->character << ": " << (code.empty() ? "0" : code) << '\n';
        return;
    }
    printCodes(node->left, code + "0");
    printCodes(node->right, code + "1");
}

int main() {
    vector<char> characters = {'a', 'b', 'c', 'd', 'e', 'f'};
    vector<int> frequencies = {5, 9, 12, 13, 16, 45};
    priority_queue<Node *, vector<Node *>, CompareFrequency> minHeap;

    for (size_t i = 0; i < characters.size(); i++)
        minHeap.push(new Node(characters[i], frequencies[i]));

    while (minHeap.size() > 1) {
        Node *left = minHeap.top();
        minHeap.pop();
        Node *right = minHeap.top();
        minHeap.pop();
        minHeap.push(new Node('\0', left->frequency + right->frequency, left, right));
    }

    cout << "Huffman codes:\n";
    printCodes(minHeap.top(), "");
}
