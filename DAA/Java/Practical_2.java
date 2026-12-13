// Practical 2: Huffman Encoding (Greedy Strategy)
import java.util.PriorityQueue;

public class Practical_2 {
    static class Node implements Comparable<Node> {
        char character;
        int frequency;
        Node left, right;

        Node(char character, int frequency, Node left, Node right) {
            this.character = character;
            this.frequency = frequency;
            this.left = left;
            this.right = right;
        }

        public int compareTo(Node other) {
            return frequency - other.frequency;
        }
    }

    static void printCodes(Node node, String code) {
        if (node.left == null && node.right == null) {
            System.out.println(node.character + ": " + (code.isEmpty() ? "0" : code));
            return;
        }
        printCodes(node.left, code + "0");
        printCodes(node.right, code + "1");
    }

    public static void main(String[] args) {
        char[] characters = {'a', 'b', 'c', 'd', 'e', 'f'};
        int[] frequencies = {5, 9, 12, 13, 16, 45};
        PriorityQueue<Node> heap = new PriorityQueue<>();

        for (int i = 0; i < characters.length; i++)
            heap.add(new Node(characters[i], frequencies[i], null, null));

        while (heap.size() > 1) {
            Node left = heap.remove();
            Node right = heap.remove();
            heap.add(new Node('\0', left.frequency + right.frequency, left, right));
        }

        System.out.println("Huffman codes:");
        printCodes(heap.remove(), "");
    }
}
