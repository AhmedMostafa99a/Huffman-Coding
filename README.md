# Python Huffman Coding

This project is a simple Python implementation of the **Huffman coding algorithm**, a widely used algorithm for lossless data compression.

The script takes a text file as input, generates Huffman codes for each character based on their frequency, compresses the text into a binary file, and then demonstrates how to decode that file back into the original text.

<img width="501" height="251" alt="image" src="https://github.com/user-attachments/assets/e9d0c625-2313-45b6-94fa-9f1b2a99b19b" />


## Features

* **Encoding:** Reads text from `huff_testcase.txt`.
* **Code Generation:** Calculates character frequencies and builds a Huffman code for each.
* **Compression:** Writes the compressed bit-string and the code table to `huff_code_output.bin`.
* **Decoding:** Reads `huff_code_output.bin`, rebuilds the code table, and decodes the message into `huff_decode_output.txt`.

---

## How It Works

### 1. Encoding Process

1.  **Count Frequencies:** The `count_freq` function reads the input string and counts the occurrences of each character using `collections.Counter`.
2.  **Calculate Probabilities:** The `entropy` function converts these counts into probabilities and stores each character as a `Node` object.
3.  **Build Codes:** The `_huff_codes_recursive` function recursively builds the Huffman codes. It works by:
    * Sorting the list of nodes by probability.
    * Taking the two nodes with the *lowest* probability.
    * Assigning a `0` to the codes of all characters in the first node and a `1` to the codes of all characters in the second node.
    * Merging the two nodes into a new parent node with their combined probability.
    * Repeating this process until only one node remains.
4.  **Write Output File:** The `huff_codes` function orchestrates this process and writes the output to `huff_code_output.bin`. This file contains:
    * **Line 1:** The complete encoded message as a string of '0's and '1's.
    * **Following Lines:** The code table, with one entry per line in the format: `[8-bit ASCII binary of char] [Huffman code]`.

### 2. Decoding Process

1.  **Read File:** The `huff_decode` function opens the `huff_code_output.bin` file.
2.  **Rebuild Table:** It reads the file, skipping the first line (the message) to read the code table. It builds a new dictionary that maps the *Huffman code* back to the *character*.
3.  **Decode Message:** It reads the first line (the encoded message) character by character.
4.  **Lookup:** It builds a `current_code` string. As it adds each new '0' or '1', it checks if `current_code` exists as a key in its rebuilt code table.
5.  **Write Character:** If a match is found, it writes the corresponding character to `huff_decode_output.txt` and clears `current_code` to start fresh.

---


---

## File Structure
